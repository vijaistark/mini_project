import { useState } from 'react'
import './App.css'
import RegisterPage from './RegisterPage'

function App() {
  const [count, setCount] = useState(0)

  return (
    <><h1> 
      <RegisterPage/>
    </h1>
    </>
  )
}

export default App
