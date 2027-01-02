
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
 * @param {boolean} dec decision model or not (regression then)
 * @return {JSON} results to plot
 */
function processEvalData(data,dec){
    // direction testing - How often is it right about the stock going up or down?
    const direction = [];

    // handle decision case
    if (dec){
        let prevPrice = 0;
        const up = data['prediction'][3]>0.5 
        for (let i = 0;i<15;i++){
            let key = Object.keys(data['stock_data']['Time Series (Daily)'])[40+i];
            let price = data['stock_data']['Time Series (Daily)'][key]
            if (i>0){
                if (price-prevPrice>0 && up || price-prevPrice<0 && !up){
                    direction.push({
                        date:key,
                        direction:1
                    });
                }
                else{
                    direction.push({
                        date:key,
                        direction:0
                    });
                }
            }
            prevPrice = price;    
        }


        return {direction}
    }
    
    // closing price comparison
    // extract predicted closing prices
    const predClosingPrices = [];
     data['prediction'].forEach(element => {
        predClosingPrices.push(element[3]);
    });;
    

    // extract difference of real and predicted clsing price and store in plottable array
    const difference = [];
    let counter = 0;
    let previousDate=0;
    for (let key in Object.keys(data['stock_data']['Time Series (Daily)'])){
        key = Object.keys(data['stock_data']['Time Series (Daily)'])[key];
        // we are looking for dates between 40 and 55 for prediction to compare it with real data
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
            // if pred and real says: go up, give a 1, else 0
            try{
            direction.push({
                date:key,
                close: (close-closePrev>=0&&predClosingPrices[counter-40]-predClosingPrices[counter-41]>=0||close.closePrev<0&&predClosingPrices[counter-40]-predClosingPrices[counter-41]<0) ? 1 : 0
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
/** combine historic and predicted Data into a large singular plottable array for analysis
 * @param {JSON} Data the full data from the API
 * @return {JSON} plottable Array of JSON's, historic data and predicted 
 */
function combineData(Data){
    
    // process the prediction
    const lastDate = Object.keys(Data["stock_data"]["Time Series (Daily)"]).sort().at(-1);
    const predicted_array = processData(lastDate, Data['prediction']);

    // get stock data to JSON
    const timeSeries = Data["stock_data"]["Time Series (Daily)"];


        const historic_array = Object.entries(timeSeries).map(
            ([date, values]) => ({
                date,
                open: Number(values["1. open"]),
                high: Number(values["2. high"]),
                low: Number(values["3. low"]),
                close: Number(values["4. close"]),
                volume: Number(values["5. volume"])
            })
        );
        // combine it with the predicted Data
        const result_array = historic_array.concat(predicted_array);
        return {
            history:historic_array,
            prediction:predicted_array,
            both:result_array,
        }

}

export {processData, performAnalysis, processEvalData, combineData};