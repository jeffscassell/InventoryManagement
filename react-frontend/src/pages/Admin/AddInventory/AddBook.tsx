import React from "react"
import Text from "../../../components/inputs/Text"
import Search from "../../../components/inputs/Search"



export default function AddBook() {

    const formStartingState = {
        title: "",
        edition: "",
        isbn: "",
        year: "",
        pages: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [authorQuery, setAuthorQuery] = React.useState("")
    const [authors, setAuthors] = React.useState<string[]>([])
    const [fetchedAuthors, setFetchedAuthors] = React.useState<string[]>([])
    const [quantity, setQuantity] = React.useState("")
    const errorsStartingState = {
        authors: "",
        isbn: "",
        year: "",
        pages: "",
        quantity: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [inventorySerials, setInventorySerials] = React.useState<string[]>([])
    const [isSubmitted, setIsSubmitted] = React.useState(false)

    const ISBN_REGEX = /^([0-9]{10}|[0-9]{13})$/
    const YEAR_REGEX = /^(19|20)[0-9]{2}$/
    const PAGES_REGEX = /^[1-9][0-9]{1,3}?$/
    const QUANTITY_REGEX = /^[1-9][0-9]?$/

    // TODO add validation for each field
    // TODO add feedback for each field
    // TODO add storage location selection



    React.useEffect(() => {
        // TODO retrieve author list through API
        setFetchedAuthors(["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"])

        // TODO retrieve storage locations through API
    }, [])

    // FEEDBACK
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
        if (formData.pages && !PAGES_REGEX.test(formData.pages))
            setErrors(oldErrors => ({
                ...oldErrors,
                pages: "Must be numbers only and cannot exceed 4 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                pages: ""
            }))
    }, [formData.pages])

    React.useEffect(() => {
        if (quantity && !QUANTITY_REGEX.test(quantity))
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: "Must be numbers only and cannot exceed 2 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: ""
            }))
    }, [quantity])



    function handleFormChange(event: React.ChangeEvent<HTMLInputElement>) {
        const {name, value} = event.currentTarget

        setFormData(oldFormData => ({
            ...oldFormData,
            [name]: value
        }))
    }

    function handleAddAuthor() {
        // append query to author list if it isn't already in it
        if (!authors.includes(authorQuery))
            setAuthors(oldAuthors => [ ...oldAuthors, authorQuery ])

        setAuthorQuery("")
    }

    function handleRemoveAuthor(authorToRemove: string) {
        setAuthors(oldAuthors => oldAuthors.filter(author => author !== authorToRemove))
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // stop processing if there are any errors reported
        if (errors.isbn || errors.pages || errors.year || errors.quantity)
            return

        // insert authors array into formData before submission
        setFormData(oldFormData => ({ ...oldFormData, authors: authors }))
        
        // TODO submit to API after development
        console.log(formData)

        // TODO receive the inventory serials from API after successful submission
        setInventorySerials([...Array(Number(quantity))].map((_, index) => `ICF-000${index}`))

        // disable all inputs and enable the Clear button
        setIsSubmitted(true)
    }

    function clearForm() {
        setFormData(formStartingState)
        setErrors(errorsStartingState)
        setAuthorQuery("")
        setQuantity("")
        setAuthors([])
        setInventorySerials([])
        setIsSubmitted(false)
    }
    


    // for quantity selected, expect an equal number of inventory serials to be returned
        // catch response and assign it to an array?
        // map through that array and display it

    return (
        <>
            <form className="form" onSubmit={handleSubmit}>
                <Text
                    id="title" value={formData.title} label="Title" onChange={handleFormChange}
                    autoComplete="off" required={true} disabled={isSubmitted}
                />
                <br />
                <br />
                


                <Search
                    value={authorQuery} list={fetchedAuthors} id="authorSearch" autoComplete="off" disabled={isSubmitted} label="Author"
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setAuthorQuery(e.target.value)} required={authors.length === 0}
                />
                <button type="button" disabled={isSubmitted} onMouseUp={handleAddAuthor}>Add Author</button>
                <br />
                {errors.authors && <span style={{ color: "red" }}>{errors.authors}</span>}
                <br />

                Selected Author{authors.length > 1 ? "s" : ""}:
                <br />
                <ol>
                    {authors.length > 0
                        ?
                            <>{authors.map(author => (
                                <li key={author}>{author} <button onMouseUp={() => handleRemoveAuthor(author)} disabled={isSubmitted}>x</button></li>
                            ))}</>
                        :
                            <li style={{ color: "red" }}>None</li>
                    }
                </ol>



                <Text id="edition" value={formData.edition} label="Book Edition" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
                <br />
                <br />

                <Text id="isbn" value={formData.isbn} label="ISBN" onChange={handleFormChange} autoComplete="off" required={true} disabled={isSubmitted} />
                {errors.isbn && <span style={{ color: "red" }}>{errors.isbn}</span>}
                <br />
                <br />

                <Text id="year" value={formData.year} label="Publishing Year" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
                {errors.year && <span style={{ color: "red" }}>{errors.year}</span>}
                <br />
                <br />

                <Text id="pages" value={formData.pages} label="Page Count" onChange={handleFormChange} autoComplete="off" disabled={isSubmitted} />
                {errors.pages && <span style={{ color: "red" }}>{errors.pages}</span>}
                <br />
                <br />
                <br />



                <Text
                    id="quantity" value={quantity} label="Quantity to Add" required={true} autoComplete="off" disabled={isSubmitted}
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setQuantity(e.target.value)}
                />
                {errors.quantity && <p style={{ color: "red" }}>{errors.quantity}</p>}
                <button disabled={isSubmitted}>Add to Inventory</button>
                <button disabled={!isSubmitted} onMouseUp={clearForm}>Clear</button>

                {inventorySerials.length > 0 &&
                    <>
                        <br />
                        <br />
                        <ol>
                            {inventorySerials.map(serial => <li key={serial}>{serial}</li>)}
                        </ol>
                    </>
                }

            </form>
        </>
    )
}