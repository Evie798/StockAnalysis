
/**
 * Adds num days to Date
 * @param {Date} date 
 * @param {Number} num 
 * @returns {Date}
 */
function incrementDate(date,num){
    const newDate = new Date(date);
    newDate.setDate(newDate.getDate() + num);
    return newDate;
}

/**
 * Takes the result of the model and turns it into JSON Format.
 * @param {Date} lastDate the last Date that is in the data 
 * @param {Array} predData the predicted results of our model 
 * @returns {JSON} of predData into stock format
 */
function processData(lastDate, predData) {
    return predData.map((entry, index) => ({
        date: incrementDate(lastDate, index + 1)
            .toISOString()
            .split("T")[0],
        open: Number(entry[0]),
        high: Number(entry[1]),
        low: Number(entry[2]),
        close: Number(entry[3])
    }));
}

export {processData};