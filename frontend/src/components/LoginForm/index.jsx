import { useState } from "react"

import { UseAuth } from "../../auth/AuthContext"

const LoginForm = () => {
    const { login } = UseAuth()
    const [username, setUsername] = useState('')
    const [password, setPassword] = useState('')

    const handleUsername = event => {
        setUsername(event.target.value)
    }

    const handlePassword = event => {
        setPassword(event.target.value)
    }

    const handleSubmit = event => {
        event.preventDefault()

        login({
            "name": username,
            "password": password
        })

        setUsername('')
        setPassword('')
    }

    return (
        <form onSubmit={handleSubmit}>
            <div>
                <label>
                    nome:
                    <input
                        type="text"
                        placeholder="usuario login"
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
                <button type="submit">login</button>
            </div>
        </form>
    )
}

export default LoginForm