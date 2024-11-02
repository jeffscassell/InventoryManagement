import { NavLink, useNavigate } from "react-router-dom"
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import useLogout from "../hooks/useLogout"
import { AccessToken } from '../types'
import Banner from "./Banner"



export default function NavBar() {

    const logout = useLogout()
    const navigate = useNavigate()
    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.accessToken ? true : false

    let isAdmin = false
    if (isLoggedIn) {
        const accessToken: AccessToken = jwtDecode(authorization.accessToken)
        isAdmin = accessToken.user.isAdmin
    }

    async function signOut() {
        await logout()
        navigate("/login")
    }



    // TODO remove dashes after CSS update
    return (
        <div className="nav-bar">
            <Banner />

            {isLoggedIn
                ?
                    <>
                        <NavLink to="/" className={({ isActive }) => isActive ? "nav-current" : ""}>Home</NavLink>--
                        <NavLink to="/inventory" className={({ isActive }) => isActive ? "nav-current" : ""}>Inventory</NavLink>--
                        {isAdmin && <><NavLink to="/admin" className={({ isActive }) => isActive ? "nav-current" : ""}>Admin</NavLink>--</>}
                        <NavLink to="/history" className={({ isActive }) => isActive ? "nav-current" : ""}>History</NavLink>--
                        <button type="button" onMouseUp={signOut}>Logout</button>
                    </>
                :
                    <>
                        <NavLink to="/login" className={({ isActive }) => isActive ? "nav-current" : ""}>Log In</NavLink>--
                        <NavLink to="/signup" className={({ isActive }) => isActive ? "nav-current" : ""}>Sign Up</NavLink>
                    </>
            }
        </div>
    )
}
