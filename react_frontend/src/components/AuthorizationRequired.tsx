import { Navigate, Outlet, useLocation } from 'react-router-dom'
import { jwtDecode } from "jwt-decode"

import useAuthorization from '../hooks/useAuthorization'
import { AccessToken } from '../types'



interface Props {
    adminRequired?: boolean
}

export default function AuthorizationRequired({ adminRequired = false }: Props) {

    const { authorization } = useAuthorization()
    const isLoggedIn = authorization?.accessToken

    // grab the URL of where the user was attempting to navigate to,
    // in case they need to be redirected to login, for a seamless
    // user experience after login (navigate to original destination)
    const location = useLocation()



    // user is not logged in
    if (!isLoggedIn) {
        // replace the browser's original attempted URL navigation with this next login page,
        // to avoid recursive back navigation to the login page (e.g., prevent going back to the same page
        // that redirects to /login over and over)
        return <Navigate to="/login" state={{ from: location }} replace />
    } else {
        // user is logged in, but admin privileges are required
        if (adminRequired) {
            const { user: isAdmin }: AccessToken = jwtDecode(authorization.accessToken)

            if (!isAdmin)
                return <Navigate to="/" replace />
        }
    }
    return <Outlet />
}
