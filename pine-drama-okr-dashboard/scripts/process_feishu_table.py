#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飞书表格数据处理脚本
用于处理 Pine Drama OKR 页面的飞书表格数据
支持多种输入格式：JSON、CSV、Excel
输出格式：结构化 JSON
"""

import json
import argparse
from pathlib import Path
from typing import List, Dict, Any

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False


def process_feishu_table(input_data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    处理飞书表格数据，转换为结构化的JSON格式
    
    Args:
        input_data: 飞书表格原始数据列表，每个元素为一行数据
        
    Returns:
        结构化的JSON数据
    """
    result = {
        "metadata": {
            "source": "https://bytedance.larkoffice.com/wiki/CNLMwAXZUieoJckZohxcTadTnXf?sheet=EYXOV4",
            "sheet_name": "pine-drama-test-v1",
            "read_range": "A-N列",
            "total_rows": len(input_data),
            "processed_at": "2026-05-12"
        },
        "metrics": []
    }
    
    for row_idx, row in enumerate(input_data, start=1):
        # 跳过第10-12行（置空处理）
        if 10 <= row_idx <= 12:
            continue
            
        metric = {
            "row_number": row_idx,
            "key_metrics": {
                "col_a": str(row.get("A", "")) if row.get("A") is not None else "",
                "col_b": str(row.get("B", "")) if row.get("B") is not None else "",
                "col_c": str(row.get("C", "")) if row.get("C") is not None else ""
            },
            "quarter_okr": str(row.get("D", "")) if row.get("D") is not None else "",
            "annual_okr": str(row.get("E", "")) if row.get("E") is not None else "",
            "annual_okr_2027": str(row.get("F", "")) if row.get("F") is not None else "",
            "annual_okr_2028": str(row.get("G", "")) if row.get("G") is not None else "",
            "description": str(row.get("O", "")) if row.get("O") is not None else "",
            "query_link": str(row.get("P", "")) if row.get("P") is not None else ""
        }
        result["metrics"].append(metric)
    
    return result


def load_from_json(file_path: str) -> List[Dict[str, Any]]:
    """从JSON文件加载飞书表格数据"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_from_csv(file_path: str) -> List[Dict[str, Any]]:
    """从CSV文件加载飞书表格数据"""
    if not PANDAS_AVAILABLE:
        raise ImportError("请先安装 pandas: pip install pandas")
    
    df = pd.read_csv(file_path)
    return df.to_dict('records')


def load_from_excel(file_path: str, sheet_name: str = None) -> List[Dict[str, Any]]:
    """从Excel文件加载飞书表格数据"""
    if not PANDAS_AVAILABLE:
        raise ImportError("请先安装 pandas: pip install pandas openpyxl")
    
    xls = pd.ExcelFile(file_path)
    
    # 如果没有指定sheet名，找第一个非空的sheet
    if sheet_name is None:
        for sheet in xls.sheet_names:
            df = pd.read_excel(file_path, sheet_name=sheet)
            df = df.dropna(how='all')
            if len(df) > 0:
                sheet_name = sheet
                break
        if sheet_name is None:
            raise ValueError("未找到非空的Sheet")
    
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    df = df.dropna(how='all')
    return df.to_dict('records')


def save_to_file(data: Dict[str, Any], output_path: str):
    """保存处理后的数据到JSON文件"""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def detect_file_type(file_path: str) -> str:
    """根据文件扩展名检测文件类型"""
    ext = Path(file_path).suffix.lower()
    if ext == '.json':
        return 'json'
    elif ext in ['.csv']:
        return 'csv'
    elif ext in ['.xlsx', '.xls']:
        return 'excel'
    else:
        return 'unknown'


def main():
    parser = argparse.ArgumentParser(description="处理飞书表格数据，输出JSON格式")
    parser.add_argument('--input', '-i', required=True, help='输入文件路径（支持JSON/CSV/Excel）')
    parser.add_argument('--output', '-o', required=True, help='输出JSON文件路径')
    parser.add_argument('--sheet', '-s', help='Excel文件的Sheet名称（仅Excel文件需要）')
    parser.add_argument('--verbose', '-v', action='store_true', help='显示详细信息')
    args = parser.parse_args()
    
    try:
        # 检测文件类型
        file_type = detect_file_type(args.input)
        
        if args.verbose:
            print(f"正在处理文件: {args.input}")
            print(f"文件类型: {file_type}")
        
        # 根据文件类型加载数据
        if file_type == 'json':
            input_data = load_from_json(args.input)
        elif file_type == 'csv':
            input_data = load_from_csv(args.input)
        elif file_type == 'excel':
            input_data = load_from_excel(args.input, args.sheet)
        else:
            print(f"警告: 无法识别文件类型 {file_type}，尝试按JSON格式读取")
            try:
                input_data = load_from_json(args.input)
            except:
                raise ValueError(f"无法读取文件，请确保文件格式为JSON/CSV/Excel")
        
        if args.verbose:
            print(f"加载了 {len(input_data)} 行数据")
        
        # 处理数据
        processed_data = process_feishu_table(input_data)
        
        if args.verbose:
            print(f"处理了 {len(processed_data['metrics'])} 个指标（已跳过第10-12行）")
        
        # 输出结果
        save_to_file(processed_data, args.output)
        print(f"数据已保存到: {args.output}")
        
        if args.verbose:
            print("\n数据预览：")
            print(json.dumps(processed_data, ensure_ascii=False, indent=2)[:500] + "...")
            
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        exit(1)


if __name__ == "__main__":
    main()
