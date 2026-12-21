import {
  Search,
  FileText,
  Filter,
  FolderOpen,
} from "lucide-react";

import "./DocumentsLibrary.css";
import {useEffect, useState } from 'react';

function getFruits() {
  return new Promise(resolve => {
    setTimeout(() => {
      resolve(["Apple", "Banana", "Cherry"]);
    }, 1000);
  });
}

function DocumentsLibrary() {
  const [fileResult, setFileResult] = useState([]);
/*
  const handleFileData = async () => {
    console.log("fileResult2")
    try {
    const response = await fetch(
        "http://localhost:5000/documents",
        {method: "GET"}
    );

    if (!response.ok) {
      throw new Error("No Files Found");
    }


      const data = await response.json();
      setFileResult(data);

      console.log(data);

    } catch (error) {
      console.error(error);
    }
  };

  fileResult.forEach((fr, index) => {
    console.log(index, fr.metadata.dates, "hh");
    const listItem = document.createElement('li');
    listItem.textContent = fileResult[index].id + fileResult[index].filename + '\n' + fileResult[index].metadata.people[0];
    document.querySelector('ul').appendChild(listItem);
  });

  const [count, setCount] = useState(0);
*/



  const [fruits, setFruits] = useState(null);

  useEffect(() => {
    async function load() {
      const response = await fetch("http://localhost:5000/documents");
      const data = await response.json();
      setFruits(data);
    }
    load();
  }, []);

  console.log(fruits);

  if (fruits === null) {
    return <p>Loading...</p>;
  }



  /*
  useEffect(() => {
    //handleFileData()

    fetch("http://localhost:5000/documents").then(response => response.json()).then(info => setFruits(info));
    console.log(info);

  }, []);*/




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
            <ul id="myUL">
              <li><a href="#">Adele</a></li>
              <li><a href="#">Agnes</a></li>

              <li><a href="#">Billy</a></li>
              <li><a href="#">Bob</a></li>

              <li><a href="#">Calvin</a></li>
              <li><a href="#">Christina</a></li>
              <li><a href="#">Cindy</a></li>
            </ul>
            <ul id="file-data">
              {fruits.map(fruits => <li key={fruits.id}>FileName: {fruits.filename} File
                type: {fruits.dType} Metadata: {fruits.metadata.people}</li>)}
            </ul>


          </div>


        </section>
      </div>

  );

}


export default DocumentsLibrary;
