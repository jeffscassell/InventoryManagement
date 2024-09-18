import React from 'react'
import { Navigate, useLocation, useNavigate } from "react-router-dom"

import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'
import useAuthorization from '../hooks/useAuthorization'



export default function Login() {

    const { authorization, setAuthorization } = useAuthorization()

    const navigate = useNavigate()
    const location = useLocation()
    const previousUrl = location?.state?.from?.pathname || "/"
    const LOGIN_URL = "/api/login"

    const formStartingState = {
        email: "",
        password: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [feedback, setFeedback] = React.useState("")



    // async due to interacting with API
    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // try {
        //     const response = await axios.post(
        //         LOGIN_URL,
        //         JSON.stringify({ email: formData.email, password: formData.password }),
        //         {
        //             headers: {"Content-Type": "application/json" },
        //             withCredentials: true
        //         }
        //     )
        //     const data = response.data
        //     const firstName = data?.firstName
        //     const lastName = data?.lastName
        //     const phone = data?.phone
        //     const accessToken = data?.accessToken
        //     setAuthorization({ email: formData.email, firstName, lastName, phone, accessToken })
        //     setFormData(formStartingState)

        //     navigate(previousUrl, { replace: true })
        // } catch (error) {
        //     if (!error?.response)
        //         setFeedback("No response from server")
        //     else if (error.response?.status === 400)
        //         setFeedback("Missing username or password")
        //     else if (error.response?.status === 401)
        //         setFeedback("Unauthorized")
        //     else
        //         setFeedback("Login failed")
        // }

        // temporary for development testing
        const adminToken = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc0FkbWluIjp0cnVlLCJpYXQiOjE3MjY2MDIwNTV9.3hhk0eM9bN7079eUiTuMHabGKDtr8N3PHPSEms9dzyc"
        const userToken = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc0FkbWluIjpmYWxzZSwiaWF0IjoxNzI2NjAyMDI5fQ.QxtXso0w9e6VhbAy5Rdwn035tde49TjLHCRADgxo3lg"

        if (formData.email === "abc123@utsa.edu" && formData.password === "abc123")
            setAuthorization({email: formData.email, firstName: "Bob", lastName: "Dole", phone: "210.555.1234", accessToken: adminToken})

        if (formData.email === "john.smith@utsa.edu" && formData.password === "password")
            setAuthorization({email: formData.email, firstName: "John", lastName: "Smith", phone: "", accessToken: userToken})

    }

    function handleChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => ({ ...oldFormData, [name]: value }))
    }

    // input validation
    React.useEffect(() => {
        // TODO implement form validation
    }, [formData.email, formData.password])



    // TODO best practice way to handle this?
    // if user is already authenticated, redirect to home page
    if (authorization?.email) {
        return <Navigate to="/" replace />
    }

    return (
        <div>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" required={true} handleChange={handleChange} />
                <Password id="password" value={formData.password} label="Password" required={true} handleChange={handleChange} />
                <button>Login</button>
            </form>
        </div >
    )
}
