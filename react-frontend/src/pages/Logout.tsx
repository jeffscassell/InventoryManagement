import React from 'react'
import { Navigate } from 'react-router-dom'

import useLogout from '../hooks/useLogout'


export default function Logout() {

    const logout = useLogout()

    // necessary to useEffect so that state can update correctly (avoid conflict with AuthorizationProvider component)
    React.useEffect(() => {
        
        async function doLogout() {
            await logout()
        }

        doLogout()
    }, [])



    return <Navigate to="/login" />
}
