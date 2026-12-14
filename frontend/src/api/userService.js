import { api } from "./client"

export const createUser = async data => {
    try {
        const payload = {
            "name": data.name,
            "password": data.password
        }

        const res = await api.post("/users", payload)

        return res.data
    } catch (error) {
        console.error("Error: ", error.response ? error.response.data : error.message)
    }
}