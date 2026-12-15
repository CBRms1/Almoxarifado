import { api } from "./client"
import logger from "../utils/logger"

export const createMaterial = async data => {
    try {
        const payload = {
            description: data.description,
            unit: data.unit
        }

        const res = await api.post("/materials", payload)

        return res.data
    } catch (error) {
        logger.error(error.response ? error.response.data : error.response)
    }
}