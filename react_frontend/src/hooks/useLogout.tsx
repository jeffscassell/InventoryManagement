import axios from "../api/axios";
import useAuthorization from "./useAuthorization";



export default function useLogout() {
    const { setAuthorization } = useAuthorization()
    
    async function logout() {
        setAuthorization({
            accessToken: ""
        })
        
        try {
            await axios.post("/api/logout",
                {},
                { withCredentials: true }
            )
        } catch (error) {
            console.error(error)
        }
    }

    return logout
}