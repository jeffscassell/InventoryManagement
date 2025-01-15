import React from 'react'
import { User } from '../../types'
import useAxiosPrivate from '../../hooks/useAxiosPrivate'
import UserRecords from './UserRecords'



export default function ManageUsers() {

    // todo add focus onto UserRecords after it's selected (to prevent screen
    // jerk between selections)
    // todo add pagination

    const axiosPrivate = useAxiosPrivate()
    const [users, setUsers] = React.useState<User[]>([])
    const [userId, setUserId] = React.useState<number>()
    const [isLoading, setIsLoading] = React.useState(false)
    const [feedback, setFeedback] = React.useState("")

    let userElements
    if (users.length > 0)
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

    React.useEffect(() => {
        if (isLoading === true)
            setIsLoading(false)
    }, [isLoading])


    async function fetchUsers() {
        try {
            const response = await axiosPrivate.get("/api/users")
            const fetchedUsers: User[] = response?.data
            const sortedUsers = fetchedUsers.sort((a, b) => a.lastName < b.lastName ? -1 : 1)
            setUsers(sortedUsers)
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

        return <button onMouseUp={() => selectUser(Number(user.id))}>
            {buttonText}
        </button>
    }


    function generateFreezeButton(user: User) {
        if (user.isFrozen)
            return <button onMouseUp={() => unFreezeUser(user.id)}>Unfreeze</button>
        else
            return <button onMouseUp={() => freezeUser(user.id)}>Freeze</button>
    }

    function selectUser(userId: number) {
        setUserId(userId)
        setIsLoading(true)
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
                `/api/users/${userId}`,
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

    //==========
    // Component
    //==========

    return (
        <div id="manage-users">
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            <div id="manage-users-top">
                <ul>
                    {users.length > 0 && userElements
                        ? userElements
                        : <li>No users found!</li>
                    }
                </ul>
            </div>

            <hr />
            
            <div id="manage-users-bottom">
                {userId && !isLoading &&
                    <UserRecords userId={userId} />
                }
            </div>
        </div>
    )
}
