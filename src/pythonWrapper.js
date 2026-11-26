

function callAPI(adress){
fetch(adress)
  .then(response => {
    if (response.ok) {
      return response.json(); 
    } else {
      throw new Error('API request failed');
    }
  })
  .then(data => {
    console.log(data); 
  })
  .catch(error => {
    console.error(error); 
  });
}
/**  Access values from the PyToJs API */
const getStockInfo = (ticker) => {return callAPI("http://127.0.0.1:5000/"+ticker)};
export {getStockInfo};
