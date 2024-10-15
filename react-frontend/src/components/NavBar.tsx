import { NavLink } from "react-router-dom"
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'
import Banner from "./Banner"



export default function NavBar() {

    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.email ? true : false

    let isAdmin
    if (isLoggedIn) {
        const accessToken: AccessToken = jwtDecode(authorization.accessToken)
        isAdmin = accessToken.isAdmin
    } else
        isAdmin = false



    // TODO remove dashes after CSS update
    return (
        <div className="nav-bar">
            <Banner />

            {isLoggedIn ?
                <>
                    <NavLink to="/" className={({ isActive }) => isActive ? "nav-current" : ""}>Home</NavLink>--
                    <NavLink to="/inventory" className={({ isActive }) => isActive ? "nav-current" : ""}>Inventory</NavLink>--
                    <NavLink to="/inventory2" className={({ isActive }) => isActive ? "nav-current" : ""}>Inventory 2</NavLink>--
                    {isAdmin && <><NavLink to="/admin" className={({ isActive }) => isActive ? "nav-current" : ""}>Admin</NavLink>--</>}
                    <NavLink to="/history" className={({ isActive }) => isActive ? "nav-current" : ""}>History</NavLink>--
                    <NavLink to="/logout" className={({ isActive }) => isActive ? "nav-current" : ""}>Logout</NavLink>
                </> :
                <>
                    <NavLink to="/login" className={({ isActive }) => isActive ? "nav-current" : ""}>Log In</NavLink>--
                    <NavLink to="/signup" className={({ isActive }) => isActive ? "nav-current" : ""}>Sign Up</NavLink>
                </>
            }
        </div>
    )
}
