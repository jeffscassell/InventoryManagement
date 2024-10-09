import React from 'react'
import { Navigate, useLocation, useNavigate } from "react-router-dom"

import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'
import useAuthorization from '../hooks/useAuthorization'

// TODO remove after development
import { authenticatedUsers } from '../sampleUsers'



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

        // TODO remove after development
        if (formData.email === "tyler.durden@utsa.edu" && formData.password === "abc123")
            setAuthorization(authenticatedUsers[0])
        if (formData.email === "john.smith@utsa.edu" && formData.password === "password")
            setAuthorization(authenticatedUsers[1])

    }

    function handleChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => ({ ...oldFormData, [name]: value }))
    }

    // input validation
    // React.useEffect(() => {
    //     // TODO implement form validation
    // }, [formData.email, formData.password])

    // TODO remove after development
    function fillAdmin() {
        setFormData({
            email: "tyler.durden@utsa.edu",
            password: "abc123"
        })
    }

    function fillUser() {
        setFormData({
            email: "john.smith@utsa.edu",
            password: "password"
        })
    }



    // if user is already authenticated, redirect
    if (authorization?.email) {
        return <Navigate to={previousUrl} replace />
    }

    return (
        <div>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" required={true} onChange={handleChange} />
                <br />
                <br />

                <Password id="password" value={formData.password} label="Password" required={true} onChange={handleChange} />
                <br />
                <br />
                
                <button>Login</button>
            </form>

            {/* TODO remove after development */}
            <br />
            <br />
            <button onMouseUp={fillAdmin}>Fill Admin Details</button>
            <button onMouseUp={fillUser}>Fill User Details</button>
        </div >
    )
}
