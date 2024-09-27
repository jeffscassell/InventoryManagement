import { NavLink } from "react-router-dom"
import { jwtDecode } from 'jwt-decode'

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'
import Banner from "./Banner"



export default function NavBar() {

    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.email ? true : false
    
    let isAdmin
    if (isLoggedIn){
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
                <NavLink to="/">Home</NavLink>--
                <NavLink to="/inventory">Inventory</NavLink>--
                {isAdmin && <><NavLink to="/admin">Admin</NavLink>--</>}
                <NavLink to="/history">History</NavLink>--
                <NavLink to="/logout">Logout</NavLink>
            </> :
            <>
                <NavLink to="/login">Log In</NavLink>--
                <NavLink to="/signup">Sign Up</NavLink>
            </>
            }
        </div>
    )
}
