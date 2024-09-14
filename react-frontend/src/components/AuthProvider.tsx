import React from 'react'



export const AuthContext = React.createContext({})



export function AuthProvider({ children }) {

    const [authorization, setAuthorization] = React.useState(undefined)

    return (
        <>
            <AuthContext.Provider value={{ authorization, setAuthorization }}>
                {children}
            </AuthContext.Provider>
        </>
    )
}
