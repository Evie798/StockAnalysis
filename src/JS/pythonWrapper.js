

async function callAPI(adress){
return fetch(adress)
  .then(response => {
    if (response.ok) {
      return response.json(); 
    } else {
      throw new Error('API request failed');
    }
  })
  .then(data => {
    console.log("pythonWrapper: Data recieved from python client") 
    return data;
  })
  .catch(error => {
    console.error(error); 
  });
}
/**  Access values from the PyToJs API */
const getStockInfo = async (ticker) => {return await callAPI("http://127.0.0.1:5000/"+ticker)};
const getPrediction = async (ticker,model) => {return await callAPI("http://127.0.0.1:5000/"+ticker+"/"+model)};
const getPredictionEval = async (ticker,model) => {return await callAPI("http://127.0.0.1:5000/"+"eval/"+ticker+"/"+model)};
export {getStockInfo, getPrediction, getPredictionEval};
