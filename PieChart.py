from matplotlib import pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from Connection import Connection
import matplotlib.pyplot as pt
class PieChart:
    @staticmethod
    def pie_chart(month):
      data_dict = {}
      data = Connection.get_info_for_pieChart(month)

      for item in data:
          data_key = item[1]
          data_value = item[0]

          if data_key in data_dict:
              data_dict[data_key].append(int(data_value))
          else:
              data_dict[data_key] = [int(data_value)]

      for key, values in data_dict.items():
          data_dict[key] = sum(values)

      return data_dict

    @staticmethod
    def show_pie_chart(month):
        labels = []
        sizes = []

        total_amount = 0
        cateogries = PieChart.pie_chart(month)

        for key, values in cateogries.items():
            total_amount += values

        for key, values in cateogries.items():
            labels.append(key)
            sizes.append((values / total_amount) * 100)

        return sizes, labels

    @staticmethod
    def create_pieChart(window, month, facecolor):
        fig = Figure(figsize=(3.7, 3.2), dpi=100, facecolor=facecolor)
        g = fig.add_subplot(111)

        sizes, labels = PieChart.show_pie_chart(month)

        patches, texts, _ = g.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)
        g.axis('equal')

        for text in texts:
            text.set_color('white')

        canvas = FigureCanvasTkAgg(fig, master=window)
        canvas.draw()
        canvas.get_tk_widget().place(x=800, y=0)
        return canvas.get_tk_widget()


    @staticmethod
    def get_info_for_bar_chart():
        info = Connection.get_last_three_months_amount()
        sums = {}
        for item in info:
            amount = item[0]
            month = item[1]

            if month in sums:
                sums[month] += amount
            else:
                sums[month] = amount

        return sums

    def create_bar_chart(self, window, facecolor):
        info = PieChart.get_info_for_bar_chart()

        labels = list(info.keys())
        values = list(info.values())

        fig = Figure(figsize=(4.5, 2.5), dpi=100, facecolor=facecolor)
        g = fig.add_subplot(111)

        bars = g.bar(labels, values, color= 'red')
        g.tick_params(axis='x', colors='white')
        g.tick_params(axis='y', colors='white')

        g.set_facecolor(facecolor)

        for bar in bars:
            bar.set_edgecolor('black')


        cnvs = FigureCanvasTkAgg(fig, master=window)
        cnvs.draw()
        cnvs.get_tk_widget().place(x=340, y=0)
        return cnvs.get_tk_widget()


