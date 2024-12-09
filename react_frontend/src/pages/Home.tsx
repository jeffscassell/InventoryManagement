import React from 'react'
import { jwtDecode } from 'jwt-decode'

import PaginatedRecords from '../components/PaginatedRecords'
import { AccessToken } from '../types'
import { Record } from '../types'
import useAxiosPrivate from '../hooks/useAxiosPrivate'
import useAuthorization from '../hooks/useAuthorization'
import Text from '../components/inputs/Text'



export default function Home() {

    const [records, setRecords] = React.useState<Record[]>([])
    const [adminRecords, setAdminRecords] = React.useState<Record[]>([])
    const [isAdmin, setIsAdmin] = React.useState(false)
    const [isDisabled, setIsDisabled] = React.useState(true)
    const [days, setDays] = React.useState("")

    const { authorization } = useAuthorization()
    const axiosPrivate = useAxiosPrivate()

    const DAYS_REGEX = /^[0-9]{1,365}$/



    React.useEffect(() => {
        fetchOpenRecords()

        if (authorization?.accessToken) {
            const token: AccessToken = jwtDecode(authorization.accessToken)
            setIsAdmin(token.user.isAdmin)
        }
    }, [])

    React.useEffect(() => {
        if (isAdmin)
            fetchOverdueRecords()
    }, [isAdmin])

    React.useEffect(() => {
        if (DAYS_REGEX.test(days))
            setIsDisabled(false)
        else
            setIsDisabled(true)
    }, [days])


    async function fetchOpenRecords() {
        try {
            const response = await axiosPrivate.get("/records")
            const records = response.data
            setRecords(records)
        } catch (error) {
            console.error(error)
        }
    }


    async function fetchOverdueRecords() {
        let urlPart = ""
        if (days) {
            urlPart = `/${days}`
        }

        try {
            const response = await axiosPrivate.get(`/records/overdue${urlPart}`)
            const adminRecords = response.data
            setAdminRecords(adminRecords)
        } catch (error) {
            console.error(error)
        }
    }


    function handleDaysChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { value } = event.currentTarget
        setDays(value)
    }


    function handleFetch() {
        fetchOverdueRecords()
    }
    

    return (
        <>
            Current Check-outs:
            <br />
            <PaginatedRecords data={records} rowsPerPage={10} hideCheckedIn={true} />

            {isAdmin &&
                <>
                    <br />
                    <br />
                    <Text
                        label="Get Check-outs Overdue in X Days" style={{ width: "50px" }}
                        id="selection" value={days} onChange={handleDaysChange}
                        autoComplete="off" maxLength={3}
                    />
                    <button type="submit" disabled={isDisabled} onMouseUp={handleFetch}>
                        Submit
                    </button>
                    <br />
                    <br />
                    
                    User Check-outs Overdue:
                    <br />
                    <PaginatedRecords data={adminRecords} rowsPerPage={10} hideCheckedIn={true} />
                    <br />
                    <br />

                    <br />
                </>
            }
        </>
    )
}
