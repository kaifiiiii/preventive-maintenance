import { useEffect, useState } from 'react'

export default function App() {
  const [status, setStatus] = useState('checking')

  useEffect(() => {
    fetch('http://127.0.0.1:8000/health')
      .then((response) => response.json())
      .then((data) => setStatus(data.status))
      .catch(() => setStatus('not reachable'))
  }, [])

  return (
    <main>
      <h1>Preventive Maintenance System</h1>
      <p>Backend: {status}</p>
    </main>
  )
}