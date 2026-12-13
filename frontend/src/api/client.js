import axios from "axios"
import { tokenStorage } from "../auth/tokenStorage"

export const api = axios.create({
    baseURL: "http://localhost:8000"
})

api.interceptors.request.use(config => {
  const token = tokenStorage.get()
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  res => res,
  error => {
    if (error.response?.status === 401) {
      tokenStorage.clear()
      window.dispatchEvent(new Event("auth:logout"))
    }
    return Promise.reject(error)
  }
)