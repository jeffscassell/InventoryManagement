import React from 'react'
import { useParams } from 'react-router-dom'

import PaginatedRecords from '../../components/PaginatedRecords'
import { Record, User } from '../../types'
import useAxiosPrivate from '../../hooks/useAxiosPrivate'



interface Props {
    userId?: number
}

export default function UserRecords(props: Props) {

    let { userId } = {
        userId: null,
        ...props
    }

    if (userId === null)
        userId = Number(useParams().id)
    
    const axiosPrivate = useAxiosPrivate()

    const [records, setRecords] = React.useState<Record[]>([])
    const [user, setUser] = React.useState<User>()
    const [feedback, setFeedback] = React.useState("")

    
    React.useEffect(() => {
        fetchUser()
        fetchUserRecords()
    }, [])


    async function fetchUser() {
        try {
            const response = await axiosPrivate.get(`/users/${userId}`)
            setUser(response.data)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.reponse?.data?.message || "Unknown error")
            }
        }
    }


    async function fetchUserRecords() {
        try {
            const response = await axiosPrivate.get(`/records/user/${userId}`)
            setRecords(response.data)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.reponse?.data?.message)
            }
        }
    }


    return (
        <div>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            {user 
                ? <>
                    <strong>Name:</strong> {user.firstName} {user.lastName}
                    <br />
                    <strong>Email:</strong> {user.email}
                    <br />
                    <strong>Phone number:</strong> {user.phone}
                    <br />
                    <strong>Administrator:</strong> {user.isAdmin ? "Yes" : "No"}
                    <br />
                    <strong>Account Frozen:</strong> {user.isFrozen ? "Yes" : "No"}
                    <br />
                    <br />
                </>
                : "User not found!"
            }

            {records.length > 0
                ? <PaginatedRecords data={records} rowsPerPage={25} />
                : "No records found!"
            }
        </div>
    )
}
