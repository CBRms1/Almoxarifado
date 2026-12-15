import { useState, useEffect } from "react"
import { getCurrentUser } from "./api/userService"

import RegisterForm from "./components/RegisterForm"
import LoginForm from "./components/LoginForm"
import MaterialForm from "./components/MaterialForm"

const App = () => {
  const [currentUser, setCurrentUser] = useState()

  useEffect(() => {
    getCurrentUser().then(setCurrentUser)
  }, []);

  return (
    <>
      <RegisterForm />

      <LoginForm />

      <MaterialForm/>

      <h2>{currentUser}</h2>
    </>
  )
}

export default App