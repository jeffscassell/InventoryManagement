import React from "react"
import Text from "../../../components/inputs/Text"
import Search from "../../../components/inputs/Search"
import useAxiosPrivate from "../../../hooks/useAxiosPrivate"
import { ItemTypes } from "../../../types"



export default function AddBook() {
    
    // TODO add storage location selection

    //================
    // Variables/State
    //================

    const axiosPrivate = useAxiosPrivate()
    
    const formStartingState = {
        title: "",
        edition: "",
        isbn: "",
        localBookNumber: "",
        year: "",
        pageCount: "",
        quantity: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [authorQuery, setAuthorQuery] = React.useState("")
    const [authors, setAuthors] = React.useState<string[]>([])
    const [fetchedAuthors, setFetchedAuthors] = React.useState<string[]>([])
    const errorsStartingState = {
        authors: "",
        isbn: "",
        localBookNumber: "",
        year: "",
        pageCount: "",
        quantity: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [inventorySerials, setInventorySerials] = React.useState<string[]>([])
    const [isSubmitted, setIsSubmitted] = React.useState(false)
    const [feedback, setFeedback] = React.useState("")

    const authorsListElements = authors.length > 0
        ?
            <>{authors.map(author => (
                <li key={author}>
                    {author} <button
                        onMouseUp={() => removeAuthor(author)} disabled={isSubmitted}
                        className="x-button"
                        >
                            x
                        </button>
                </li>
            ))}</>
        :
            <li style={{ color: "red" }}>None</li>
    
    //==========================
    // Validation Regex Patterns
    //==========================

    const ISBN_REGEX = /^([0-9]{10}|[0-9]{13})$/
    const LOCAL_BOOK_NUMBER_REGEX = /^[0-9]{4}$/
    const YEAR_REGEX = /^(19|20)[0-9]{2}$/
    const PAGES_REGEX = /^[1-9][0-9]{1,3}?$/
    const QUANTITY_REGEX = /^[1-9][0-9]?$/

    //==========
    // Functions
    //==========

    React.useEffect(() => {
        fetchAuthors()

        // TODO retrieve storage locations through API
    }, [])


    async function fetchAuthors() {
        try {
            const response = await axiosPrivate.get("/api/authors")
            const authors = response?.data
            setFetchedAuthors(authors)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback("Could not retrieve author list")
            }
        }
    }


    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        setFeedback("")

        // stop processing if there are any errors reported
        if (Object.values(errors).some(error => error !== ""))
            return

        if (!formData.isbn && !formData.localBookNumber) {
            setFeedback("Either ISBN or Local Book Number is required!")
            return
        }
        
        if (formData.isbn && formData.localBookNumber) {
            setFeedback("Either ISBN or Local Book Number is required, not both! (ISBN preferred)")
            return
        }

        try {
            const response = await axiosPrivate.post(
                `/api/allItems/${ItemTypes.BOOK}`,
                formData
            )
            const serials = response?.data
            setInventorySerials(serials)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else if (error.response?.status === 400) {
                const validationErrors = JSON.stringify(error.response.data)
                setFeedback(`Validation errors in submission: ${validationErrors}`)
            } else if (error.response?.status === 500) {
                setFeedback("Internal server error occurred")
            } else {
                setFeedback("Unknown error occurred")
            }

            return
        }

        // disable all inputs and enable the Clear button
        setIsSubmitted(true)
    }


    function handleFormChange(event: React.ChangeEvent<HTMLInputElement>) {
        const {name, value} = event.currentTarget

        setFormData(oldFormData => ({
            ...oldFormData,
            [name]: value
        }))
    }


    function addAuthor(event: React.FormEvent) {
        event.preventDefault()
        
        // append query to author list if it isn't already in it
        if (!authors.includes(authorQuery)){
            setAuthors(oldAuthors => [ ...oldAuthors, authorQuery ])

            if(!fetchedAuthors.includes(authorQuery))
                setFetchedAuthors(oldAuthors => [...oldAuthors, authorQuery])
        }
        setAuthorQuery("")
    }


    function removeAuthor(authorToRemove: string) {
        setAuthors(oldAuthors => oldAuthors.filter(author => author !== authorToRemove))
    }


    function clearForm() {
        setFormData(formStartingState)
        setErrors(errorsStartingState)
        setAuthorQuery("")
        setAuthors([])
        setInventorySerials([])
        setIsSubmitted(false)
    }

    //===========
    // Validation
    //===========

    React.useEffect(() => {
        if (authorQuery && authors.length === 0)
            setErrors(oldErrors => ({
                ...oldErrors,
                authors: "Must include at least 1 author"
            }))
        else if (authorQuery)
            setErrors(oldErrors => ({
                ...oldErrors,
                authors: "Don't forget to add the author!"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                authors: ""
            }))
    }, [authorQuery])

    React.useEffect(() => {
        if (formData.isbn || formData.localBookNumber) {
            setFeedback("")
        }
    }, [formData.isbn, formData.localBookNumber])

    React.useEffect(() => {
        if (formData.localBookNumber && !LOCAL_BOOK_NUMBER_REGEX.test(formData.localBookNumber))
            setErrors(oldErrors => ({
                ...oldErrors,
                localBookNumber: "Must be 4 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                localBookNumber: ""
            }))
    }, [formData.localBookNumber])

    React.useEffect(() => {
        setFormData(oldFormData => ({ ...oldFormData, authors: authors}))
    }, [authors])

    React.useEffect(() => {
        if (formData.isbn && !ISBN_REGEX.test(formData.isbn))
            setErrors(oldErrors => ({
                ...oldErrors,
                isbn: "ISBN must be 10 or 13 digits long and include only numbers"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                isbn: ""
            }))
    }, [formData.isbn])

    React.useEffect(() => {
        if (formData.year && !YEAR_REGEX.test(formData.year))
            setErrors(oldErrors => ({
                ...oldErrors,
                year: "Not a valid year"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                year: ""
            }))
    }, [formData.year])

    React.useEffect(() => {
        if (formData.pageCount && !PAGES_REGEX.test(formData.pageCount))
            setErrors(oldErrors => ({
                ...oldErrors,
                pageCount: "Must be numbers only and cannot exceed 4 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                pageCount: ""
            }))
    }, [formData.pageCount])

    React.useEffect(() => {
        if (formData.quantity && !QUANTITY_REGEX.test(formData.quantity))
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: "Must be numbers only and cannot exceed 2 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: ""
            }))
    }, [formData.quantity])

    //==========
    // Component
    //==========

    return (
        <>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            
            <Text
                label="Title" value={formData.title} id="title" onChange={handleFormChange}
                autoComplete="off" required={true} disabled={isSubmitted}
            />
            <br />
            
            <form onSubmit={addAuthor}>
                <Search
                    value={authorQuery} list={fetchedAuthors} id="authorSearch" autoComplete="off" disabled={isSubmitted} label="Author"
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setAuthorQuery(e.target.value)} required={authors.length === 0}
                />
                <button
                    style={{ marginLeft: "10px" }}
                    disabled={isSubmitted}
                >
                    Add Author
                </button>
            </form>
            {errors.authors && <span style={{ color: "red" }}>{errors.authors}</span>}
            <br />

            <h4>Selected Author{authors.length > 1 ? "s*" : "*"}</h4>
            <ol>
                {authorsListElements}
            </ol>
            <br />

            <Text id="isbn" value={formData.isbn} label="ISBN" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
            {errors.isbn && <span style={{ color: "red" }}>{errors.isbn}</span>}
            <br />

            <Text id="localBookNumber" value={formData.localBookNumber} label="Local Book Number" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
            {errors.localBookNumber && <span style={{ color: "red" }}>{errors.localBookNumber}</span>}
            <br />

            <Text id="edition" value={formData.edition} label="Book Edition" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
            <br />

            <Text id="year" value={formData.year} label="Publishing Year" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
            {errors.year && <span style={{ color: "red" }}>{errors.year}</span>}
            <br />

            <Text id="pageCount" value={formData.pageCount} label="Page Count" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
            {errors.pageCount && <span style={{ color: "red" }}>{errors.pageCount}</span>}
            <br />
            <br />
            
            <form className="form" onSubmit={handleSubmit}>
                <Text
                    id="quantity" value={formData.quantity} label="Quantity to Add" required={true} autoComplete="off" disabled={isSubmitted}
                    onChange={handleFormChange}
                />
                {errors.quantity && <p style={{ color: "red" }}>{errors.quantity}</p>}
                <button disabled={isSubmitted} style={{ marginLeft: "10px" }}>
                    Add to Inventory
                </button>
                <button type="button" disabled={!isSubmitted} onMouseUp={clearForm} style={{ marginLeft: "10px" }}>
                    Clear
                </button>
            </form>

            {inventorySerials.length > 0 &&
                <>
                    <br />
                    <br />
                    <ol>
                        {inventorySerials.map(serial => <li key={serial}>{serial}</li>)}
                    </ol>
                </>
            }
        </>
    )
}