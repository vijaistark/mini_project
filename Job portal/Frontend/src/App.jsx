import { useState } from 'react'
import './App.css'
import RegisterPage from './RegisterPage'
import LoginPage from './LoginPage'

function App() {
  const [count, setCount] = useState(0)

  return (
    <><h1> 
      {/* <RegisterPage/> */}
      <LoginPage/>
    </h1>
    </>
  )
}

export default App
