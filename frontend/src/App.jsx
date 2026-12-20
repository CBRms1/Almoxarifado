import { UseAuth } from "./auth/AuthContext"

import LoginForm from "./components/LoginForm"
import MaterialForm from "./components/MaterialForm"
import RegisterForm from "./components/RegisterForm"

const App = () => {
  const { user, isLoggedIn, loading } = UseAuth()

  if (loading) return <p>Loading...</p>

  return (
    <div>
      {isLoggedIn ? (
        <>
          <h2>Hello, {user.name}</h2>

          <MaterialForm />
        </>
      ) : (
        <>
          <RegisterForm />

          <LoginForm />
        </>
      )}
    </div>
  )
}

export default App