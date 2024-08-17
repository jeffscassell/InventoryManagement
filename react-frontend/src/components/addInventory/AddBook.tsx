import React from "react"

interface BookAttribute {
    label: string,
    isRequired: boolean,
    inputType: string
}

export default function AddBook() {

    const bookAttributes: BookAttribute[] = [
        {label: "Title", isRequired: true, inputType: "inputField"},
        {label: "Author", isRequired: true, inputType: "datalist"},
        {label: "Book Edition", isRequired: false, inputType: "inputField"},
        {label: "ISBN (10 or 13)", isRequired: true, inputType: "inputField"},
        {label: "Publishing Year", isRequired: false, inputType: "inputField"},
        {label: "Page Count", isRequired: false, inputType: "inputField"}
    ]

    const formElements = bookAttributes.map((attribute, index) => {
            switch (attribute.inputType) {
                case "inputField":
                    return <input type="text" key={index} />
                case "datalist":
                    return <>
                            <input 
                                list={attribute.label} 
                                name={"selected" + attribute.label}
                                id={"selected" + attribute.label}
                                // add divs/className for CSS
                            />
                            <datalist id={attribute.label}>
                                {authors.map((author, index) => <option value={author} key={index} />)}
                            </datalist>
                        </>
                default:
                    return "Error"
            }
    })

    const [authors, setAuthors] = React.useState<string[]>(["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"])

    const [bookFormData, setBookFormData] = React.useState(
        {
            //TODO: Add attribute names and default values from Mock Database
        }
    )

    function handleOnMouseUp(event) {
        const {name, value, type, checked} = event.target
        setBookFormData(prevBookFormData => {
            return {
                ...prevBookFormData,
                //TODO: handle other types as necessary
                [name]: type === "checkbox" ? checked : value
            }
        })
    }

    React.useEffect(() => {
        // retrieve book attributes through API
        setBookAttributes()
        // retrieve author list through API
    }, [])
    
    return(
        <form>
            {formElements}
            <button onMouseUp={handleOnMouseUp}>Add to Inventory</button>
        </form>
    )
    // render input fields
    
}