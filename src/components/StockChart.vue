
<script setup>
import { computed } from 'vue'

const props = defineProps({
  data: {
    type: Array,
    required: true
  },
  ticker: {
    type: String,
    default: 'Stock'
  }
})

const chartOptions = computed(() => ({
  theme: 'light2',
  title: {
    text: `${props.ticker} Historical Prices`
  },
  charts: [{
    axisX: {
      valueFormatString: 'DD MMM YY'
    },
    axisY: {
      prefix: '$'
    },
    data: [{
      type: 'candlestick',
      yValueFormatString: '$#,##0.00',
      dataPoints: props.data.map(item => ({
        x: new Date(item.date),
        y: [
          item.open,
          item.high,
          item.low,
          item.close
        ]
      }))
    }]
  }],
  navigator: {
    slider: {
      minimum: new Date(props.data[0]?.date),
      maximum: new Date(props.data[props.data.length - 1]?.date)
    }
  },
  rangeSelector: {
    enabled: true
  }
}))
</script>

<template>
  <div class="Stockchart">
  <CanvasJSStockChart
    :options="chartOptions"
    :styles="{ width: '100%', height: '450px' }"
  />
  </div>
</template>
