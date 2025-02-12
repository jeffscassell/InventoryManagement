import { NavLink } from "react-router-dom"
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'
import Banner from "./Banner"



export default function NavBar() {
    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.accessToken ? true : false

    let isAdmin = false
    if (isLoggedIn) {
        const accessToken: AccessToken = jwtDecode(authorization.accessToken)
        isAdmin = accessToken.user.isAdmin
    }



    return (
        <>
            <Banner />
            
            {isLoggedIn
                ?
                <>
                    <div className="navbar-main">
                        <NavLink to="/" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>Home</NavLink>
                        <NavLink to="/inventory" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>Inventory</NavLink>
                        {isAdmin && <NavLink to="/admin" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>Admin</NavLink>}
                        <NavLink to="/history" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>History</NavLink>
                    </div>
                </>
                :
                <>
                    <div className="navbar-main">
                    <NavLink to="/login" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>Log In</NavLink>
                    <NavLink to="/signup" className={({ isActive }) => isActive ? "navbar-main-active" : "navbar-main-option"}>Sign Up</NavLink>
                    </div>
                </>
            }
        </>
    )
}
