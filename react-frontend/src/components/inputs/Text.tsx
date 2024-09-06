import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    required: boolean,
    handleChange: React.ChangeEventHandler
}

export default function Text(props: Props) {
    
  return (
    <div className="form--text">
        <label htmlFor={props.id}>{props.label}</label>
                <br />
                <input
                    type="text"
                    required={props.required}
                    className=""
                    name={props.id}
                    value={props.value}
                    onChange={props.handleChange}
                    id={props.id}
                />
    </div>
  )
}
