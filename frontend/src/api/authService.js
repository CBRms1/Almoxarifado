import { api } from "./client"
import { tokenStorage } from "../auth/tokenStorage"
import { getCurrentUser } from "./userService"

export const login = async data => {

    try {
        const payload = {
            "name": data.name,
            "password": data.password
        }
        const res = await api.post("/auth/login", payload)

        tokenStorage.set(res.data.access_token)

        const currentUser = getCurrentUser()

        return currentUser
    } catch (error) {
        console.error("Error", error.response ? error.response.data : error.message)
    }
}