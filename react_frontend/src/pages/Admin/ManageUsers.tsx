import React from 'react'
import { Link } from 'react-router-dom'

import { User } from '../../types'
import useAxiosPrivate from '../../hooks/useAxiosPrivate'



export default function ManageUsers() {

    // todo add pagination
    // todo add the number of records to the records button (e.g., Records (12))

    const axiosPrivate = useAxiosPrivate()
    const [users, setUsers] = React.useState<User[]>([])
    const [feedback, setFeedback] = React.useState("")

    let userElements
    if (users)
        userElements = users.map(user => {
            const adminTag = <>[<span style={{color: "red"}}>Admin</span>] </>
            
            let name
            if (user.isFrozen)
                name = <span style={{ color: "blue" }}>{user.firstName} {user.lastName}</span>
            else
                name = `${user.firstName} ${user.lastName}`

            return <li key={user.email} style={{ marginBottom: "10px" }}>
                    {user.isAdmin && adminTag}{name} {generateButtons(user)}
                </li>
        })


    React.useEffect(() => {
        fetchUsers()
    }, [])


    async function fetchUsers() {
        try {
            const response = await axiosPrivate.get("/users")
            const fetchedUsers = response?.data
            setUsers(fetchedUsers)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }
        }
    }

    
    function generateButtons(user: User) {
        const permission = generatePermissionButton(user)
        const records = generateRecordsButton(user)
        const freeze = generateFreezeButton(user)
        return <>{permission} {records} {freeze}</>
    }


    function generatePermissionButton(user: User) {
        if (user.isAdmin)
            return <button onMouseUp={() => removeAdmin(user.id)}>Remove Admin</button>
        else
            return <button onMouseUp={() => grantAdmin(user.id)}>Grant Admin</button>
    }


    function generateRecordsButton(user: User) {
        const buttonText = user.records ? `Records (${user.records})` : "Records"
        
        return <Link to={`/admin/user-records/${user.id}`}><button>
            {buttonText}
        </button></Link>
    }


    function generateFreezeButton(user: User) {
        if (user.isFrozen)
            return <button onMouseUp={() => unFreezeUser(user.id)}>Unfreeze</button>
        else
            return <button onMouseUp={() => freezeUser(user.id)}>Freeze</button>
    }

    
    function grantAdmin(userId: string) {
        modifyUser(userId, "admin", true)
    }
    
    function removeAdmin(userId: string) {
        modifyUser(userId, "admin", false)
    }
    
    function freezeUser(userId: string) {
        modifyUser(userId, "freeze", true)
    }

    function unFreezeUser(userId: string) {
        modifyUser(userId, "freeze", false)
    }

    async function modifyUser(userId: string, property: string, state: boolean) {
        try {
            await axiosPrivate.patch(
                `/users/${userId}`,
                {
                    "property": property,
                    "state": state
                }
            )
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }

            return
        }

        // todo update to maintain page state after pagination implemented
        fetchUsers()
    }


    return (
        <div>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            <ul>
                {userElements
                    ? userElements
                    : <li>None</li>
                }
            </ul>
        </div>
    )
}
