import React from 'react'
import { AuthorizationContext } from '../components/AuthorizationProvider'



export default function useAuthorization() {
    return React.useContext(AuthorizationContext)
}