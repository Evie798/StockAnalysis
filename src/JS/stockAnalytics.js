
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
/**
 * get important Values for analysis like Volatility for predicted Data
 * @param {JSON} predData
 * @returns {JSON} pairs of end results 
 */
function performAnalysis(predData){
    const range = [];
    const closingPrices = [];
    const firstDate = new Date(predData[0]['date']).toLocaleDateString("en-US");
    console.log("Date:",firstDate);

    Object.values(predData)
    .filter(item => item && item.date)
    .forEach(item => {
        range.push({date:item.date, close:Math.abs(item.high - item.low)});
        closingPrices.push(item.close);
    });
    const SMA20 =closingPrices.slice(0,20).reduce((val1,val2) => val1+val2,0)/20;
    const alpha =2/13
    const EMA12 = [];
    // calculate RSI and EMA
    const wins = [];
    const losses = [];
    for (let price=1; price<closingPrices.length;price++){
        // EMA Calculation
        if (price>11){
            EMA12.push(
                {
                    date:incrementDate(firstDate,price).toISOString().split("T")[0],
                    close:closingPrices.slice(price-12,price).reduce(
                        (val1,val2) => (1-alpha)*val1+alpha*val2,closingPrices[0])
                    }
                );
        }

        // RSI calculation
        if (closingPrices[price]>closingPrices[price-1]){
            wins.push(closingPrices[price]-closingPrices[price-1]);
        }
        else if (closingPrices[price]<closingPrices[price-1]){
            losses.push(closingPrices[price]-closingPrices[price-1]);
        }
        else{
            continue;
        }
    }
    const avgGain = wins/closingPrices.length;
    const avgLos = losses/closingPrices.length;
    const RSI = 100-(100/(avgGain/avgLos));
    // TODO: complete
    return {
        closingPrices,
        range,
        SMA20,
        EMA12,
        RSI,
    };
}

/** get Comparison of Stock Performance and real data
 * @param {JSON} data gotten by API
 * @return {JSON} results to plot
 */
function processEvalData(data){
    // closing price comparison
    
    // extract predicted closing prices
    const predClosingPrices = [];
     data['prediction'].forEach(element => {
        predClosingPrices.push(element[3]);
    });;
    
    // direction testing - How often is it right about the stock going up or down?
    const direction = [];

    // extract difference of real and predicted clsing price and store in plottable array
    const difference = [];
    let counter = 0;
    let previousDate=0;
    for (let key in Object.keys(data['stock_data']['Time Series (Daily)'])){
        key = Object.keys(data['stock_data']['Time Series (Daily)'])[key];
        if (counter > 55){
            break;
        }
        if (counter >40){
            // append difference
            let close = data['stock_data']['Time Series (Daily)'][key]['4. close'];
            let closePrev = data['stock_data']['Time Series (Daily)'][previousDate]['4. close'];
            difference.push({
                date:key,
                close:Math.abs(
                    close-predClosingPrices[counter-40]
                )
            });
            // append correct Direction
            try{
            direction.push({
                date:key,
                close: (close-closePrev>0&&predClosingPrices[counter-40]-predClosingPrices[counter-41]>0||close.closePrev<0&&predClosingPrices[counter-40]-predClosingPrices[counter-41]<0) ? 1 : 0
            })
        } catch (error) {continue;}
        

        }
        counter += 1;
        previousDate = key;
        
    }
    return {
        difference,
        direction,
    };

}

export {processData, performAnalysis, processEvalData};