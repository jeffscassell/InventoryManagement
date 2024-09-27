import { User } from "./types"



const userToken = {
	"firstName": "John",
	"lastName": "Smith",
	"phone": "210.555.1234",
	"isAdmin": false
}

const adminToken = {
	"firstName": "Tyler",
	"lastName": "Durden",
	"phone": "210.555.1234",
	"isAdmin": true
}

export const users: User[] = [
	{
		email: "tyler.durden@utsa.edu",
		accessToken: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdE5hbWUiOiJUeWxlciIsImxhc3ROYW1lIjoiRHVyZGVuIiwicGhvbmUiOiIyMTAuNTU1LjEyMzQiLCJpc0FkbWluIjp0cnVlLCJpYXQiOjE3MjcyNDkyNDB9.DQAUw40kRElghFa0VCNQtqR8uuerq4nenlL0JWoXnEc"
	}, {
		email: "john.smith@utsa.edu",
		accessToken: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJmaXJzdE5hbWUiOiJKb2huIiwibGFzdE5hbWUiOiJTbWl0aCIsInBob25lIjoiMjEwLjU1NS4xMjM0IiwiaXNBZG1pbiI6ZmFsc2UsImlhdCI6MTcyNzI0OTI5Mn0.Ml7HGCW00MJ3a5CtMI0ZoZjEeesqVqPm3L_vKFZ8lRk"
	}
]