import { useState, useEffect, useContext, createContext } from "react"
import { getCurrentUser } from "../api/userService"
import { tokenStorage } from "./tokenStorage"
import { login as loginRequest } from "../api/authService"

const AuthContext = createContext(null)

export const UseAuth = () => {
    const ctx = useContext(AuthContext)
    if (ctx === null) {
        throw new Error("useAuth must be used inside <AuthProvider>")
    }
    return ctx
}

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null)
    const [loading, setLoading] = useState(true)

    const login = async data => {
        await loginRequest(data)
        const currentUser = await getCurrentUser()
        setUser(currentUser)
        return currentUser
    }

    const logout = () => {
        tokenStorage.clear()
        setUser(null)
    }


    useEffect(() => {
        let cancelled = false

        getCurrentUser()
            .then((u) => { if (!cancelled) setUser(u) })
            .catch(() => { if (!cancelled) setUser(null) })
            .finally(() => { if (!cancelled) setLoading(false) })

        return () => { cancelled = true }
    }, [])

    const isLoggedIn = !!user

    const value = { user, setUser, isLoggedIn, loading, login, logout }

    return <AuthContext value={value}>{children}</AuthContext>
}