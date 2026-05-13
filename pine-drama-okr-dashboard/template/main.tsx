import { StrictMode } from 'react'
import ReactDOM from 'react-dom/client'

import '@aeolus/web-application-kit/polyfills'
import '@/styles/index.css'

import App from './App'

ReactDOM.createRoot(document.getElementById('root') as HTMLElement).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
