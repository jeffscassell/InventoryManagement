import React from 'react'
import Text from '../components/inputs/Text'
import Email from '../components/inputs/Email'
import Password from '../components/inputs/Password'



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
    const emailRegex = /^[a-zA-Z0-9._%+-]{1,}[a-zA-Z0-9._%+-].{1,}@(utsa|my.utsa).edu$/
    const nameRegex = /^[a-zA-Z' -]{2,}$/
    const passwordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{10,}$/
    const phoneRegex = /^\d{3}[-. ]?\d{3}[-. ]?\d{4}$/



    function handleChange(event: React.FormEvent<HTMLInputElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // if any errors, don't submit
        if (errors.email || errors.firstName || errors.lastName || errors.phone || errors.password || errors.matchPassword)
            return

        // submit to API
        // if success, navigate to login page
        // else, display error(s)

        console.log(formData)
    }

    // check for email meeting criteria
    React.useEffect(() => {
        if (formData.email && !emailRegex.test(formData.email))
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
        if (formData.firstName && !nameRegex.test(formData.firstName))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    firstName: "Name must only include letters and hyphens and be 2+ characters"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, firstName: ""}))
    }, [formData.firstName])

    // check for last name meeting criteria
    React.useEffect(() => {
        if (formData.lastName && !nameRegex.test(formData.lastName))
            setErrors(oldErrors => {
                return {
                    ...oldErrors,
                    lastName: "Name must only include letters and hyphens and be 2+ characters"
                }
            })
            else
                setErrors(oldErrors => ({...oldErrors, lastName: ""}))
    }, [formData.lastName])

    // check for phone number meeting criteria
    React.useEffect(() => {
        if (formData.phone && !phoneRegex.test(formData.phone))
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
        if (formData.password && !passwordRegex.test(formData.password))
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
        <div className="signup">
            <form onSubmit={handleSubmit}>
                <Email id="email" value={formData.email} label="Email" required={true} handleChange={handleChange} />
                {errors.email && <p style={{ color: "red" }}>{errors.email}</p>}
                <br />

                <Text id="firstName" value={formData.firstName} label="First Name" required={true} handleChange={handleChange} />
                {errors.firstName && <p style={{ color: "red" }}>{errors.firstName}</p>}
                <br />

                <Text id="lastName" value={formData.lastName} label="Last Name" required={true} handleChange={handleChange} />
                {errors.lastName && <p style={{ color: "red" }}>{errors.lastName}</p>}
                <br />

                <Text id="phone" value={formData.phone} label="Phone Number" required={false} handleChange={handleChange} />
                {errors.phone && <p style={{ color: "red" }}>{errors.phone}</p>}
                <br />

                <Password id="password" value={formData.password} label="Password" required={true} handleChange={handleChange} />
                {errors.password && <p style={{ color: "red" }}>{errors.password}</p>}
                <br />

                <Password id="matchPassword" value={formData.matchPassword} label="Confirm Password" required={true} handleChange={handleChange} />
                {errors.matchPassword && <p style={{ color: "red" }}>{errors.matchPassword}</p>}
                <br />
                <br />

                <button>Sign Up</button>
            </form>
        </div >
    )
}
