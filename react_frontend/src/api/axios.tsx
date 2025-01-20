import axios from "axios"



const BASE_URL = "http://iotinventory.com"

export default axios.create({
    baseURL: BASE_URL
})

// used after user has logged in
// with interceptors (useAxiosPrivate hook), will send along the user's access token for authenticated requests,
// and make sending the refresh token cookie (withCredentials below) an available option for every request,
// so the access token can be refreshed when it expires
export const axiosPrivate = axios.create({
    baseURL: BASE_URL,
    headers: { "Content-Type": "application/json" },
    withCredentials: true
})