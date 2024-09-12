import React from 'react'
import { Navigate } from 'react-router-dom'

import { AuthContext } from '../components/AuthProvider'



export default function Logout() {

    const { setAuthorization } = React.useContext(AuthContext)

    setAuthorization(undefined)

    return (
        <Navigate to="/login" />
    )
}
