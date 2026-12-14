import { useState, useEffect } from "react"
import { getCurrentUser } from "./api/userService"

import RegisterForm from "./components/RegisterForm"
import LoginForm from "./components/LoginForm"

const App = () => {
  const [currentUser, setCurrentUser] = useState()

  useEffect(() => {
    getCurrentUser().then(setCurrentUser)
  }, []);

  return (
    <>
      <RegisterForm />

      <LoginForm />

      <h2>{currentUser}</h2>
    </>
  )
}

export default App