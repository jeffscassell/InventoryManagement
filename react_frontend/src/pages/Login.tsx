import React from 'react'
import { Navigate, useLocation, useNavigate } from "react-router-dom"

import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'
import useAuthorization from '../hooks/useAuthorization'
import axios from '../api/axios'



export default function Login() {

    const { authorization, setAuthorization } = useAuthorization()

    const navigate = useNavigate()
    const location = useLocation()
    const previousUrl = location?.state?.from?.pathname || "/"

    const formStartingState = {
        email: "",
        password: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [feedback, setFeedback] = React.useState("")


    // async due to interacting with API
    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        setFeedback("")
        if (formData.email === "" || formData.password === "")
            return

        try {
            const response = await axios.post(
                "/api/authenticate",
                JSON.stringify({ email: formData.email, password: formData.password }),
                {
                    headers: {"Content-Type": "application/json" },
                    withCredentials: true
                }
            )
            const accessToken = response?.data?.accessToken

            setAuthorization({ accessToken })
            setFormData(formStartingState)

            navigate(previousUrl, { replace: true })

        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                const errorMessage = error.response?.data?.message
                const status = error.response?.status

                if (status === 400) {
                    setFeedback(errorMessage)
                } else if (status === 401) {
                    setFeedback(errorMessage)
                } else {
                    setFeedback(errorMessage)
                }
            }
        }
    }


    function handleChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => ({ ...oldFormData, [name]: value }))
    }


    // todo input validation
    // React.useEffect(() => {
        //
    // }, [formData.email, formData.password])

    
    // TODO remove after development
    function fillAdmin() {
        setFormData({
            email: "tyler.durden@utsa.edu",
            password: "Apassword!1"
        })
    }

    function fillUser() {
        setFormData({
            email: "john.smith@utsa.edu",
            password: "Apassword!1"
        })
    }



    // if user is already authenticated, redirect
    if (authorization?.accessToken) {
        return <Navigate to={previousUrl} replace />
    }

    return (
        <div id="login">
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" onChange={handleChange} />
                <br />
                <br />
                
                <Password id="password" value={formData.password} label="Password" onChange={handleChange} />
                <br />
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
