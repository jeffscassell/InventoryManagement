import React from 'react'
import { Link } from 'react-router-dom'

import { users as sampleUsers } from '../../sampleUsers'
import { User } from '../../types'



export default function ManageUsers() {

    // TODO update after API development
    const [users, setUsers] = React.useState<User[]>(sampleUsers)
    const [feedback, setFeedback] = React.useState("")

    const userElements = users.map(user => {
        const adminTag = <>[<span style={{color: "red"}}>Admin</span>] </>
        
        let name
        if (user.isFrozen)
            name = <span style={{ color: "blue" }}>{user.firstName} {user.lastName}</span>
        else
            name = `${user.firstName} ${user.lastName}`

        return <li key={user.email}>
                {user.isAdmin && adminTag}{name} {generateButtons(user)}
            </li>
    })



    React.useEffect(() => {
        // TODO fetch users from API
    }, [])
    
    function generateButtons(user: User) {
        const permission = generatePermissionButton(user)
        const records = generateRecordsButton(user)
        const freeze = generateFreezeButton(user)
        return <>{permission} {records} {freeze}</>
    }

    function generatePermissionButton(user: User) {
        if (user.isAdmin)
            return <button onMouseUp={() => removeAdmin(user.userId)}>Remove Admin</button>
        else
            return <button onMouseUp={() => grantAdmin(user.userId)}>Grant Admin</button>
    }

    function generateRecordsButton(user: User) {
        return <Link to={`/admin/user-records/${user.userId}`}><button>Records</button></Link>
    }

    function generateFreezeButton(user: User) {
        if (user.isFrozen)
            return <button onMouseUp={() => unFreezeUser(user.userId)}>Unfreeze</button>
        else
            return <button onMouseUp={() => freezeUser(user.userId)}>Freeze</button>
    }

    
    
    function grantAdmin(userId: number) {
        // TODO update after API development

        setUsers(oldUsers => oldUsers.map(user => {
            if (user.userId === userId)
                return { ...user, isAdmin: true }
            else
                return user
        }))
    }
    
    function removeAdmin(userId: number) {
        // TODO update after API development
        
        setUsers(oldUsers => oldUsers.map(user => {
            if (user.userId === userId)
                return { ...user, isAdmin: false }
            else
                return user
        }))
    }
    
    function freezeUser(userId: number) {
        // TODO update after API development

        setUsers(oldUsers => oldUsers.map(user => {
            if (user.userId === userId)
                return { ...user, isFrozen: true }
            else
                return user
        }))
    }

    function unFreezeUser(userId: number) {
        // TODO update after API development

        setUsers(oldUsers => oldUsers.map(user => {
            if (user.userId === userId)
                return { ...user, isFrozen: false }
            else
                return user
        }))
    }



    // TODO add pagination for users
    return (
        <div>
            {feedback !== "" &&
                <span>
                    {feedback}
                    <br />
                </span>}

            <ul>
                {userElements}
            </ul>
        </div>
    )
}
