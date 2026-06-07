/*
 * 
 *
 * 
 * 
*/
async function main() {
  console.time("Pyodide Loading Time");
  let pyodide = await loadPyodide();
  console.timeEnd("Pyodide Loading Time");
  return pyodide;
};
let pyodideReadyPromise = main();