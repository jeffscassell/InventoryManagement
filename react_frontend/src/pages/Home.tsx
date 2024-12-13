import React from 'react'
import { jwtDecode } from 'jwt-decode'

import PaginatedRecords from '../components/PaginatedRecords'
import { AccessToken } from '../types'
import { Record } from '../types'
import useAxiosPrivate from '../hooks/useAxiosPrivate'
import useAuthorization from '../hooks/useAuthorization'



export default function Home() {

    const [records, setRecords] = React.useState<Record[]>([])
    const [overdueRecords, setOverdueRecords] = React.useState<Record[]>([])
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
            setOverdueRecords(adminRecords)
        } catch (error) {
            console.error(error)
        }
    }


    function handleDaysChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { value } = event.currentTarget
        setDays(value)
    }


    function handleFetch(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        fetchOverdueRecords()
    }
    

    return (
        <div id="home">
            <strong>Current Check-outs:</strong>
            <br />

            <div className="home-data">
                {records.length > 0
                    ? <PaginatedRecords data={records} rowsPerPage={10} hideCheckedIn={true} />
                    : "No records!"
                }
            </div>

            {isAdmin &&
                <>
                    <br />
                    <br />
                    <form onSubmit={handleFetch}>
                        Get Check-outs Overdue in X Days:
                        <br />

                        <div className="home-data">
                            <input type="text"
                                style={{ width: "50px", marginRight: "15px" }}
                                placeholder="0"
                                id="selection" value={days} onChange={handleDaysChange}
                                autoComplete="off" maxLength={3}
                            />
                            <button className="button" type="submit" disabled={isDisabled}>
                                Submit
                            </button>
                        </div>
                    </form>
                    <br />
                    <br />
                    
                    <strong>User Check-outs Overdue:</strong>
                    <br />
                    
                    <div className="home-data">
                        {overdueRecords.length > 0
                            ? <PaginatedRecords data={overdueRecords} rowsPerPage={10} hideCheckedIn={true} />
                            : "No records!"
                        }
                    </div>
                    <br />
                    <br />

                    <br />
                </>
            }
        </div>
    )
}
