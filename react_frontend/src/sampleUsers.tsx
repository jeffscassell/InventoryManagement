import { User, UserAuthentication } from "./types"



// const userToken = {
// 	"user": {
// 		"id": "0",
// 		"firstName": "John",
// 		"lastName": "Smith",
// 		"phone": "(210) 555-4321",
// 		"isAdmin": false,
// 		"isFrozen": false,
// 		"records": "0"
// 	},
// 	"exp": "2024-10-31 16:45:00:0000",
// 	"iat": "2024-10-31 16:30:00:0000",
// 	"sub": "access"
// }

// const adminToken = {
// 	"user": {
// 		"id": "0",
// 		"firstName": "Tyler",
// 		"lastName": "Durden",
// 		"phone": "(210) 555-1234",
// 		"isAdmin": true,
// 		"isFrozen": false,
// 		"records": "1"
// 	},
// 	"exp": "2024-10-31 16:45:00:0000",
// 	"iat": "2024-10-31 16:30:00:0000",
// 	"sub": "access"
// }

export const authenticatedUsers: UserAuthentication[] = [
	{
		// "tyler.durden@utsa.edu"
		accessToken: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdE5hbWUiOiJUeWxlciIsImxhc3ROYW1lIjoiRHVyZGVuIiwicGhvbmUiOiIyMTAuNTU1LjEyMzQiLCJpc0FkbWluIjp0cnVlLCJpYXQiOjE3MjcyNDkyNDB9.DQAUw40kRElghFa0VCNQtqR8uuerq4nenlL0JWoXnEc"
	}, {
		// "john.smith@utsa.edu"
		accessToken: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdE5hbWUiOiJKb2huIiwibGFzdE5hbWUiOiJTbWl0aCIsInBob25lIjoiMjEwLjU1NS4xMjM0IiwiaXNBZG1pbiI6ZmFsc2UsImlhdCI6MTcyNzI0OTI5Mn0.Ml7HGCW00MJ3a5CtMI0ZoZjEeesqVqPm3L_vKFZ8lRk"
	}
]

export const users: User[] = [
	{
		id: "0",
		email: "tyler.durden@utsa.edu",
		firstName: "Tyler",
		lastName: "Durden",
		phone: "210.555.1234",
		isAdmin: true,
		isFrozen: false,
		records: "0"
	}, {
		id: "1",
		email: "john.smith@utsa.edu",
		firstName: "John",
		lastName: "Smith",
		phone: "210.555.1234",
		isAdmin: false,
		isFrozen: false,
		records: "3"
	}, {
		id: "2",
		email: "jane.doe@utsa.edu",
		firstName: "Jane",
		lastName: "Doe",
		phone: "210.555.1234",
		isAdmin: false,
		isFrozen: false,
		records: "0"
	}, {
		id: "3",
		email: "edward.norton@utsa.edu",
		firstName: "Edward",
		lastName: "Norton",
		phone: "210.555.1234",
		isAdmin: false,
		isFrozen: false,
		records: "0"
	}, {
		id: "4",
		email: "margot.robbie@utsa.edu",
		firstName: "Margot",
		lastName: "Robbie",
		phone: "210.555.1234",
		isAdmin: false,
		isFrozen: true,
		records: "0"
	}
]