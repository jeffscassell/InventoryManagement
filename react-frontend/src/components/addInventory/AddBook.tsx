import React from "react"

// interface BookAttribute {
//     label: string,
//     isRequired: boolean,
//     inputType: string
// }

export default function AddBook() {

    // const formElements = bookAttributes.map((attribute, index) => {
    //         switch (attribute.inputType) {
    //             case "text":
    //                 return <input type="text" key={index} onChange={handleOnChange} value={attribute.formData} />
    //             case "datalist":
    //                 return <>
    //                         <input 
    //                             list={attribute.label} 
    //                             name={"selected" + attribute.label}
    //                             id={"selected" + attribute.label}
    //                             onChange={handleOnChange}
    //                             value={attribute.formData}
    //                             // add divs/className for CSS
    //                         />
    //                         <datalist id={attribute.label}>
    //                             {authors.map((author, index) => <option value={author} key={index} />)}
    //                         </datalist>
    //                     </>
    //             default:
    //                 return "Error"
    //         }
    // })

    const [authors, setAuthors] = React.useState<string[]>(["Dan Abnett", "OccupyTheWeb", "Glen Cook", "Brandon Sanderson"])

    const [formData, setFormData] = React.useState(
        {
            title: "",
            author: "",
            edition: "",
            isbn: "",
            year: "",
            pages: ""
        }
    )

    const id = React.useId()

    function handleOnChange(event: React.FormEvent<HTMLInputElement>) {
        const {name, value} = event.currentTarget
        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>){
        event.preventDefault()

        // prevent submitting if required fields are empty
        if (!formData.title || !formData.author || !formData.isbn){
            alert("Required fields are missing")
            return
        }

        // TODO submit formData to API
        console.log(formData)
    }

    // React.useEffect(() => {
    //     // retrieve author list through API
    // }, [])

    // const [bookAttributes, setBookAttributes] = React.useState([
    //     {label: "Title", isRequired: true, inputType: "text", formData: ""},
    //     {label: "Author", isRequired: true, inputType: "datalist", formData: ""},
    //     {label: "Book Edition", isRequired: false, inputType: "text", formData: ""},
    //     {label: "ISBN (10 or 13)", isRequired: true, inputType: "text", formData: ""},
    //     {label: "Publishing Year", isRequired: false, inputType: "text", formData: ""},
    //     {label: "Page Count", isRequired: false, inputType: "text", formData: ""}
    // ])
    
    return(
        <form className="form" onSubmit={handleSubmit}>
            <label htmlFor={id+"-title"}>Title</label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="title"
                value={formData.title}
                onChange={handleOnChange}
                id={id+"-title"}
            />
            <br />
            <label htmlFor={id+"-author"}>Author</label>
            <br />
            <input
                type="search"
                className="form--input required"
                name="author"
                value={formData.author}
                onChange={handleOnChange}
                id={id+"-author"}
                list={id+"-authorDatalist"}
            />
            <datalist id={id+"-authorDatalist"}>
                {authors.map((author, index) => <option value={author} key={index} />)}
            </datalist>
            <br />
            <label htmlFor={id+"-bookEdition"}>Book Edition</label>
            <br />
            <input
                type="text"
                className="form--input"
                name="edition"
                value={formData.edition}
                onChange={handleOnChange}
                id={id+"-bookEdition"}
            />
            <br />
            <label htmlFor={id+"-isbn"}>ISBN </label>
            <br />
            <input
                type="text"
                className="form--input required"
                name="isbn"
                value={formData.isbn}
                onChange={handleOnChange}
                id={id+"-isbn"}
            />
            <br />
            <label htmlFor={id+"-publishingYear"}>Publishing Year </label>
            <br />
            <input
                type="text"
                className="form--input"
                name="year"
                value={formData.year}
                onChange={handleOnChange}
                id={id+"-publishingYear"}
            />
            <br />
            <label htmlFor={id+"-pageCount"}>Page Count </label>
            <br />
            <input
                type="text"
                className="form--input"
                name="pages"
                value={formData.pages}
                onChange={handleOnChange}
                id={id+"-pageCount"}
            />
            <br />
            <button>Add to Inventory</button>
        </form>
    )
}