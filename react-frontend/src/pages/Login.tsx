import React from 'react'
import { Navigate } from "react-router-dom"

import { AuthContext } from '../components/AuthProvider'
import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'



export default function Login() {

    const { authorization, setAuthorization } = React.useContext(AuthContext)

    const [formData, setFormData] = React.useState({
        email: "",
        password: ""
    })



    function handleSubmit(event) {
        event.preventDefault()

        // post data to API
        // if success
        //      setAuthorization
        //      navitate to /
        // else, report error

        // temporary for development testing
        console.log(formData)
        if (formData.email === "abc123@utsa.edu" && formData.password === "abc123")
            setAuthorization({email: formData.email, password: formData.password})

    }

    function handleChange(event: React.FormEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => ({ ...oldFormData, [name]: value }))
    }

    // input validation
    React.useEffect(() => {
        // TODO implement validation
    }, [formData.email, formData.password])



    if (authorization) {
        return <Navigate to="/" replace />
    }

    return (
        <div>
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" required={true} handleChange={handleChange} />
                <Password id="password" value={formData.password} label="Password" required={true} handleChange={handleChange} />
                <button>Login</button>
            </form>
        </div >
    )
}
