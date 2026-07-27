import { useState } from "react";


function App() {

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");



  async function askAI(){

    const response = await fetch(
      `http://127.0.0.1:8000/ask?question=${question}`
    );

    const data = await response.json();

    setAnswer(data.answer);

  }



  return (

    <div style={{padding:"40px"}}>

      <h1>
        Skylark Business Intelligence Agent
      </h1>


      <input

        style={{
          width:"500px",
          padding:"10px"
        }}

        value={question}

        onChange={
          (e)=>setQuestion(e.target.value)
        }

        placeholder="Ask business question..."
      />


      <button
        onClick={askAI}
        style={{
          marginLeft:"10px",
          padding:"10px"
        }}
      >
        Ask
      </button>


      <h2>
        Answer
      </h2>


      <p>
        {answer}
      </p>


    </div>

  )

}


export default App;