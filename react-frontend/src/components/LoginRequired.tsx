import React from 'react'
import { Navigate, Outlet } from 'react-router-dom'

import { AuthContext } from './AuthProvider'



export default function LoginRequired() {

    const { authorization } = React.useContext(AuthContext)


    
    if (!authorization)
        return <Navigate to="/login" />

    return <Outlet />
}
