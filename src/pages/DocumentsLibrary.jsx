import {
  Search,
  FileText,
  Filter,
  FolderOpen,
} from "lucide-react";

import "./DocumentsLibrary.css";
import {useEffect, useState } from 'react';



function DocumentsLibrary() {
  const [fileResult, setFileResult] = useState([]);



  const [query, setQuery] = useState('');
  const [fruits, setFruits] = useState(null);
  const [toDelete, setToDelete] = useState(null);



  useEffect(() => {

    async function load() {
      try {
        const response = await fetch("http://localhost:5000/documents");
        const data = await response.json();
        setFruits(data);
      } catch (error){
        console.error('Error fetching data:', error);
      }
    }
    load();



  }, []);


  if (fruits === null) {
    return <p>Loading...</p>;
  }

  const onDelete = async (event) => {
    console.log(event.target.value);
    const response = await fetch(
        "http://localhost:5000/documents",
        {
          method: "POST",
          body: event.target.value,
        });
    const data = await response.json();
    setFruits(data);
    window.location.reload();
  }



  /*
  const filteredResults = fruits.filter(fruits =>
    fruits.metadata.filename.toLowerCase().includes(query.toLowerCase())
  );*/

  const filteredResults = fruits.filter(uga);
  console.log(fruits);
  function uga(fruits){
    if (query.slice(0,2) === 'p:'){
      console.log(fruits.metadata.people, "jj");
      let newQuery = query.replace("p:", "");
      const lowercased = fruits.metadata.people.map(bla => bla.toLowerCase());
      return lowercased.includes(newQuery.toLowerCase());

    } else if (query.slice(0,2) === 'd:'){
      let newQuery = query.replace("d:", "");
      const lowercased = fruits.metadata.dates.map(bla => bla.toLowerCase());
      return lowercased.includes(newQuery.toLowerCase());
    }
    else if (query.slice(0,2) === 'o:'){
      let newQuery = query.replace("o:", "");
      const lowercased = fruits.metadata.organizations.map(bla => bla.toLowerCase());
      return lowercased.includes(newQuery.toLowerCase());
    }
    else{
      return fruits.metadata.filename.toLowerCase().includes(query.toLowerCase());
    }

  }




  return (
      <div className="documents-library-page">
        <div className="page-heading">
          <h1>Documents Library</h1>
          <p>
            Browse and manage your stored legal documents.
          </p>
        </div>

        <section className="library-toolbar">
          <div className="library-search">
            <Search size={19}/>


            <input
                type="text"
                placeholder="Search documents by name..."
                aria-label="Search documents by name"
                id="myInput"
                value={query}
				onChange={(e) => setQuery(e.target.value)}
            />
          </div>

          <button className="filter-button">
            <Filter size={18}/>
            Filters
          </button>
        </section>

        <section className="library-container">
          <div className="library-heading">
            <div>
              <h2>All Documents</h2>
              <p>Your uploaded legal records will appear here.</p>
            </div>

            <span className="document-count">{fruits.length} Documents </span>
          </div>

          <div className="library-empty-state">
            <div className="library-empty-icon">
            <FolderOpen size={36}/>
            </div>

            <h3>No documents found</h3>

            <p>
              Documents will appear here once they have
              been uploaded and stored.
            </p>
          </div>

          <div className="library-full-state">

            <ul id="file-data">
              {filteredResults.map(fruits => <li key={fruits.id}>FileName: {fruits.metadata.filename} File
                type: {fruits.dType} Metadata: {fruits.metadata.people}
                <button value={fruits.id} onClick={onDelete}>delete{fruits.id}</button>
              </li>)}
            </ul>


          </div>


        </section>
      </div>

  );

}


export default DocumentsLibrary;
