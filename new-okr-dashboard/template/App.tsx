import sourceHtml from './original.html?raw'

export default function App() {
  return (
    <iframe
      title="original-page"
      srcDoc={sourceHtml}
      style={{
        width: '100%',
        height: '100vh',
        border: '0',
        display: 'block',
        background: '#fff',
      }}
    />
  )
}
