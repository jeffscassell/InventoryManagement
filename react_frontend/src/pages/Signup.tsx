import React from 'react'
import { useNavigate } from 'react-router-dom'

import Text from '../components/inputs/Text'
import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'
import axios from '../api/axios'



export default function Signup() {

    const formStartingState = {
        email: "",
        firstName: "",
        lastName: "",
        phone: "",
        password: "",
        matchPassword: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const errorsStartingState = {
        email: "",
        firstName: "",
        lastName: "",
        phone: "",
        password: "",
        matchPassword: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [feedback, setFeedback] = React.useState("")
    
    const EMAIL_REGEX = /^[a-zA-Z0-9._%+-]{2,18}\.[a-zA-Z0-9._%+-]{2,18}@(utsa|my.utsa).edu$/
    const NAME_REGEX = /^[a-zA-Z' -]{2,18}$/
    const PASSWORD_REGEX = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$!%*?&])[A-Za-z\d@#$!%*?&]{10,}$/
    const PHONE_REGEX = /^\d{3}[-. ]?\d{3}[-. ]?\d{4}$/

    const SIGNUP_URL = "/register"
    const navigate = useNavigate()



    function handleChange (event: React.ChangeEvent<HTMLInputElement>): void {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        setFeedback("")

        // if any errors, stop
        if (Object.values(errors).some(error => error !== ""))
            return

        try {
            await axios.post(
                SIGNUP_URL,
                JSON.stringify({
                    email: formData.email,
                    firstName: formData.firstName,
                    lastName: formData.lastName,
                    phone: formData.phone,
                    password: formData.password
                }),
                {
                    headers: { "Content-Type": "application/json" },
                    withCredentials: true  // use the refresh token stored in the http-only cookie
                }
            )

            // TODO add navigation to email verification

            // if we made it this far without any errors, continue to login page
            navigate("/login")

        } catch (error: any) {
            if (!error?.response)
                setFeedback("No response from server")
            else {
                if (error.response?.status === 409)
                    setFeedback(error.response?.data?.message)
                else
                    setFeedback("Sign-up failed, unknown error")
            }
        }
    }


    // FORM FEEDBACK PARAGRAPHS
    // check for email meeting criteria
    React.useEffect(() => {
        if (formData.email && !EMAIL_REGEX.test(formData.email))
            setErrors((oldErrors) => {
                return {
                    ...oldErrors,
                    email: "Must begin with \"john.doe\" and end with \"@my.utsa.edu\", or \"@utsa.edu\""
                }
            })
        else
            setErrors(oldErrors => ({...oldErrors, email: ""}))
    }, [formData.email])

    // check for first name meeting criteria
    React.useEffect(() => {
        if (formData.firstName && !NAME_REGEX.test(formData.firstName))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    firstName: "Name must only include letters/hyphens and be 2+ characters"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, firstName: ""}))
    }, [formData.firstName])

    // check for last name meeting criteria
    React.useEffect(() => {
        if (formData.lastName && !NAME_REGEX.test(formData.lastName))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    lastName: "Name must only include letters/hyphens and be 2+ characters"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, lastName: ""}))
    }, [formData.lastName])

    // check for phone number meeting criteria
    React.useEffect(() => {
        if (formData.phone && !PHONE_REGEX.test(formData.phone))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    phone: "Not a valid phone number; only numbers, dashes, periods, and spaces allowed for 10 digits"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, phone: ""}))
    }, [formData.phone])

    // check for password meeting criteria
    React.useEffect(() => {
        if (formData.password && !PASSWORD_REGEX.test(formData.password))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    password: "Password must contain at least 1 of each category and be 10+ characters: uppercase letter, lowercase letter, digit, and special character"
                }
            })
        else
            setErrors(oldErrors => ({...oldErrors, password: ""}))
    }, [formData.password])

    // check for passwords matching
    React.useEffect(() => {
        if (formData.password !== formData.matchPassword)
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    matchPassword: "Passwords do not match"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, matchPassword: ""}))
    }, [formData.matchPassword])



    return (
        <div id="signup">
            <form onSubmit={handleSubmit}>
                {feedback &&
                    <>
                        <br />
                        <span style={{ color: "red" }}>{feedback}</span>
                        <br />
                    </>
                }

                <Email id="email" value={formData.email} label="Email" required={true} autoComplete="off" onChange={handleChange} />
                <br />
                {errors.email && <span style={{ color: "red" }}>{errors.email}</span>}
                <br />

                <Text id="firstName" value={formData.firstName} label="First Name" required={true} autoComplete="off" onChange={handleChange} />
                <br />
                {errors.firstName && <span style={{ color: "red" }}>{errors.firstName}</span>}
                <br />

                <Text id="lastName" value={formData.lastName} label="Last Name" required={true} autoComplete="off" onChange={handleChange} />
                <br />
                {errors.lastName && <span style={{ color: "red" }}>{errors.lastName}</span>}
                <br />

                <Text id="phone" value={formData.phone} label="Phone Number" autoComplete="off" onChange={handleChange} />
                <br />
                {errors.phone && <span style={{ color: "red" }}>{errors.phone}</span>}
                <br />

                <Password id="password" value={formData.password} label="Password" required={true} autoComplete="off" onChange={handleChange} />
                <br />
                {errors.password && <span style={{ color: "red" }}>{errors.password}</span>}
                <br />

                <Password id="matchPassword" value={formData.matchPassword} label="Confirm Password" required={true} autoComplete="off" onChange={handleChange} />
                <br />
                {errors.matchPassword && <span style={{ color: "red" }}>{errors.matchPassword}</span>}
                <br />
                <br />

                <button>Sign Up</button>
            </form>
        </div >
    )
}
