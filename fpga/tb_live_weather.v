`timescale 1ns/1ps

module tb_live_weather;

reg clk;
reg rst;

reg [15:0] temp;
reg [15:0] humidity;
reg [15:0] pressure;
reg [15:0] wind;

reg [15:0] actual_temp;
reg [15:0] actual_rain;
reg [15:0] actual_wind;

wire [15:0] pred_temp;
wire [15:0] pred_rain;
wire [15:0] pred_wind;

integer file;

// =========================
// DUT
// =========================

weather_fpga_gem dut (

    .clk(clk),
    .rst(rst),

    .temp(temp),
    .humidity(humidity),
    .pressure(pressure),
    .wind(wind),

    .actual_temp(actual_temp),
    .actual_rain(actual_rain),
    .actual_wind(actual_wind),

    .pred_temp(pred_temp),
    .pred_rain(pred_rain),
    .pred_wind(pred_wind)

);

// =========================
// CLOCK
// =========================

always #5 clk = ~clk;

// =========================
// TEST
// =========================

initial begin

    clk = 0;
    rst = 1;

    temp = 0;
    humidity = 0;
    pressure = 0;
    wind = 0;

    actual_temp = 0;
    actual_rain = 0;
    actual_wind = 0;

    #20;

    rst = 0;

    forever begin

        // =========================
        // Read Live Sensor File
        // =========================

        file = $fopen("C:/temp_viv/weather_fpga_gem/weather_fpga_gem.sim/sensor_values.txt", "r");

        if (file != 0) begin

            $fscanf(file, "%d\n", temp);
            $fscanf(file, "%d\n", humidity);
            $fscanf(file, "%d\n", pressure);
            $fscanf(file, "%d\n", wind);

            $fclose(file);

            $display("\n===== LIVE FPGA INPUTS =====");

            $display("Temp     = %d K", temp);
            $display("Humidity = %d %%", humidity);
            $display("Pressure = %d hPa", pressure);
            $display("Wind     = %d", wind);

        end

        #100;

        $display("\n===== FPGA PREDICTIONS =====");

        $display("Pred Temp = %d", pred_temp);
        $display("Pred Rain = %d", pred_rain);
        $display("Pred Wind = %d", pred_wind);

        #2000;

    end

end

endmodule