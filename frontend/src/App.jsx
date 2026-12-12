import { useEffect, useState } from "react"

import api from "./api.js"

const App = () => {
  const [users, setUsers] = useState([])

  useEffect(() => {
    api
      .get("/auth/root")
      .then(res => setUsers([res.data]))
      .catch(err => {
        console.error("Erro ao listar usuários: ", err)
      })
  }, [])

  return (
    <>
      <h1>Hello world</h1>
      <ol>
        {users.map((user, index) => (
          <li key={index}>{user.message}</li>
        ))}
      </ol>
    </>
  )
}

export default App