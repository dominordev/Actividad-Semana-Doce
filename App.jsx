// 

import { useEffect, useState } from "react";


function App() {


  const [usuarios, setUsuarios] = useState([]);


  const [nuevoUsuario, setNuevoUsuario] = useState({

    nombre: "",
    correo: "",
    edad: ""

  });



  const handleInputChange = (e) => {

    const {name, value} = e.target;


    setNuevoUsuario({

      ...nuevoUsuario,

      [name]: value

    });

  };



  const cargarUsuarios = () => {


    fetch("http://127.0.0.1:5001/usuarios")

    .then(response => response.json())

    .then(data => setUsuarios(data));


  };





  const handleSubmitUser = (e) => {

    e.preventDefault();



    fetch(
      "http://127.0.0.1:5001/usuarios",
      {

        method:"POST",

        headers:{

          "Content-Type":"application/json"

        },

        body: JSON.stringify(nuevoUsuario)

      }

    )

    .then(response => response.json())

    .then(()=>{


      setNuevoUsuario({

        nombre:"",
        correo:"",
        edad:""

      });


      cargarUsuarios();


    })

    .catch(error=>console.log(error));


  };





  useEffect(()=>{

    cargarUsuarios();

  },[]);





  return (

    <div>


      <h2>Crear estudiante</h2>


      <form onSubmit={handleSubmitUser}>


        <input

          name="nombre"

          placeholder="Nombre"

          value={nuevoUsuario.nombre}

          onChange={handleInputChange}

        />



        <input

          name="correo"

          placeholder="Correo"

          value={nuevoUsuario.correo}

          onChange={handleInputChange}

        />



        <input

          name="edad"

          placeholder="Edad"

          value={nuevoUsuario.edad}

          onChange={handleInputChange}

        />



        <button>

          Guardar

        </button>


      </form>




      <h2>Estudiantes registrados</h2>


      <table border="1">


        <thead>

          <tr>

            <th>ID</th>

            <th>Nombre</th>

            <th>Correo</th>

            <th>Edad</th>

          </tr>

        </thead>


        <tbody>


          {

            usuarios.map((usuario)=>(

              <tr key={usuario.id}>

                <td>{usuario.id}</td>

                <td>{usuario.nombre}</td>

                <td>{usuario.correo}</td>

                <td>{usuario.edad}</td>


              </tr>

            ))

          }


        </tbody>


      </table>



    </div>

  );

}


export default App;