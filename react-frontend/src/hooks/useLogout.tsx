// import axios from "../api/axios";
// import useAuthorization from "./useAuthorization";



// export default function useLogout() {
//     const { setAuthorization } = useAuthorization()
    
//     async function logout() {
//         setAuthorization({
//             email: "",
//             firstName: "",
//             lastName: "",
//             phone: "",
//             accessToken: ""
//         })
        
//         try {
//             await axios("/logout", { withCredentials: true })
//         } catch (error) {
//             console.error(error)
//         }
//     }

//     return logout
// }