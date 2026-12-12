import { useState } from "react"

const RegisterForm = () => {
    const [username, setUsername] = useState('')

    const handleUsername = event => {
        setUsername(event.target.value)
    }

    return (
        <form action="">
            <input 
                type="text" 
                placeholder="novo usuário" 
                onChange={handleUsername}
                value={username}
            />

        </form>
    )
}

export default RegisterForm