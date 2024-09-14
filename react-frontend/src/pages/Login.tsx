import React from 'react'
import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'
import { Navigate } from 'react-router-dom'



export default function Login() {

    // TODO replace with real check
    const isLoggedIn = true

    const [formData, setFormData] = React.useState({
        email: "",
        password: ""
    })



    function handleChange(event: React.FormEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => ({ ...oldFormData, [name]: value }))
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // attempt to login to API
        // if success, navigate to home
        // else, display error(s)
        console.log(formData)
    }



    if (isLoggedIn)
        return <Navigate to="/" replace />



    return (
        <div className="login">
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" handleChange={handleChange} />
                <br />

                <Password id="password" value={formData.password} label="Password" handleChange={handleChange} />
                <br />
                <br />

                <button>Login</button>
            </form>
        </div >
    )
}
