import { api } from "./client"
import { tokenStorage } from "../auth/tokenStorage"

export const createUser = async data => {
    try {
        const payload = {
            "name": data.name,
            "password": data.password
        }

        const res = await api.post("/auth/create", payload)

        console.log("status: ", res.status)
        console.log("data: ", res.data)

        return res.data
    } catch (error) {
        console.error("Error: ", error.response ? error.response.data : error.message)
    }
}

export const login = async data => {
    try {
        const payload = {
            "name": data.name,
            "password": data.password
        }
        const res = await api.post("/auth/login", payload)

        tokenStorage.set(res.data.access_token)

        return res.data
    } catch (error) {
        console.error("Error", error.response ? error.response.data : error.message)
    }
}