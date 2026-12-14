import { useState } from "react"

import { createUser } from "../../api/userService"

const RegisterForm = () => {
    const [username, setUsername] = useState('')
    const [password, setPassword] = useState('')

    const handleUsername = event => {
        setUsername(event.target.value)
    }

    const handlePassword = event => {
        setPassword(event.target.value)
    }

    const handleSubmit = async event => {
        event.preventDefault()

        createUser({
            "name": username,
            "password": password
        })

        setUsername('')
        setPassword('')
    }

    return (
        <form onSubmit={handleSubmit} method="POST">
            <div>
                <label>
                    nome:
                    <input
                        type="text"
                        placeholder="novo usuário"
                        onChange={handleUsername}
                        value={username}
                    />
                </label>
                <label>
                    senha:
                    <input
                        type="password"
                        placeholder="12345"
                        onChange={handlePassword}
                        value={password}
                    />
                </label>
            </div>
            <div>
                <button type="submit">criar conta</button>
            </div>
        </form>
    )
}

export default RegisterForm