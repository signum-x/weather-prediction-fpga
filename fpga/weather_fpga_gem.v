`timescale 1ns/1ps

module weather_fpga_gem(
    input clk,
    input rst,

    // ================= SENSOR INPUTS =================
    input [15:0] temp,        // Kelvin
    input [15:0] humidity,    // %
    input [15:0] pressure,    // hPa
    input [15:0] wind,        // m/s

    // ================= ACTUAL VALUES FOR LEARNING =================
    input [15:0] actual_temp,
    input [15:0] actual_rain, // scaled x100
    input [15:0] actual_wind,

    // ================= PREDICTIONS =================
    output reg signed [15:0] pred_temp,
    output reg signed [15:0] pred_rain,
    output reg signed [15:0] pred_wind
);


// ============================================================
// BIAS REGISTERS (ONLINE LEARNING PARAMETERS)
// ============================================================

reg signed [15:0] bias_temp;
reg signed [15:0] bias_rain;
reg signed [15:0] bias_wind;


// ============================================================
// DECISION TREE OUTPUTS
// ============================================================

wire [15:0] temp_tree;
wire [15:0] rain_tree;
wire [15:0] wind_tree;


// ============================================================
// TEMPERATURE TREE - CORRECTED THRESHOLDS
// ============================================================

assign temp_tree =
    (temp <= 301) ?
        ((temp <= 298) ?
            ((temp <= 296) ? 295 : 297) :
            ((temp <= 300) ? 299 : 301)
        ) :
        ((temp <= 304) ?
            ((temp <= 302) ? 302 : 303) :
            ((temp <= 306) ? 305 : 307)
        );


// ============================================================
// RAINFALL TREE (scaled x100)
// ============================================================

assign rain_tree =
    (humidity <= 82) ?
        ((wind <= 6) ?
            ((humidity <= 76) ? 0 : 3) :
            ((pressure <= 989) ? 56 : 9)
        ) :
        ((wind <= 5) ?
            ((pressure <= 994) ? 13 : 5) :
            ((wind <= 10) ? 22 : 158)
        );


// ============================================================
// WIND SPEED TREE
// ============================================================

assign wind_tree =
    (wind <= 4) ?
        ((wind <= 2) ?
            ((wind <= 1) ? 1 : 2) :
            ((wind <= 3) ? 3 : 4)
        ) :
        ((wind <= 6) ?
            ((wind <= 5) ? 5 : 6) :
            ((wind <= 8) ? 7 : 8)
        );


// ============================================================
// PIPELINE REGISTERS
// ============================================================

reg signed [15:0] base_temp;
reg signed [15:0] base_rain;
reg signed [15:0] base_wind;

reg signed [15:0] pred_temp_reg;
reg signed [15:0] pred_rain_reg;
reg signed [15:0] pred_wind_reg;


// ============================================================
// COMBINATIONAL PREDICTIONS
// ============================================================

wire signed [15:0] pred_temp_comb;
wire signed [15:0] pred_rain_comb;
wire signed [15:0] pred_wind_comb;

assign pred_temp_comb = base_temp + bias_temp;
assign pred_rain_comb = base_rain + bias_rain;
assign pred_wind_comb = base_wind + bias_wind;


// ============================================================
// ERROR CALCULATION
// ============================================================

wire signed [15:0] error_temp;
wire signed [15:0] error_rain;
wire signed [15:0] error_wind;

assign error_temp = actual_temp - pred_temp_comb;
assign error_rain = actual_rain - pred_rain_comb;
assign error_wind = actual_wind - pred_wind_comb;


// ============================================================
// BIAS SATURATION (PREVENT EXPLOSION)
// ============================================================

wire signed [15:0] bias_temp_new;
wire signed [15:0] bias_rain_new;
wire signed [15:0] bias_wind_new;

assign bias_temp_new = bias_temp + (error_temp >>> 3);
assign bias_rain_new = bias_rain + (error_rain >>> 3);
assign bias_wind_new = bias_wind + (error_wind >>> 3);

// Saturation limits: +/- 200 (generous but safe)
wire signed [15:0] bias_temp_sat;
wire signed [15:0] bias_rain_sat;
wire signed [15:0] bias_wind_sat;

assign bias_temp_sat = (bias_temp_new > 200) ? 200 :
                       (bias_temp_new < -200) ? -200 : bias_temp_new;

assign bias_rain_sat = (bias_rain_new > 200) ? 200 :
                       (bias_rain_new < -200) ? -200 : bias_rain_new;

assign bias_wind_sat = (bias_wind_new > 200) ? 200 :
                       (bias_wind_new < -200) ? -200 : bias_wind_new;


// ============================================================
// MAIN PIPELINE
// ============================================================

always @(posedge clk) begin

    // ========================================================
    // RESET
    // ========================================================

    if (rst) begin

        bias_temp <= 0;
        bias_rain <= 0;
        bias_wind <= 0;

        base_temp <= 0;
        base_rain <= 0;
        base_wind <= 0;

        pred_temp_reg <= 0;
        pred_rain_reg <= 0;
        pred_wind_reg <= 0;

        pred_temp <= 0;
        pred_rain <= 0;
        pred_wind <= 0;

    end

    // ========================================================
    // NORMAL OPERATION
    // ========================================================

    else begin

        // ----------------------------------------------------
        // STAGE 1 : DECISION TREE INFERENCE
        // ----------------------------------------------------

        base_temp <= temp_tree;
        base_rain <= rain_tree;
        base_wind <= wind_tree;


        // ----------------------------------------------------
        // STAGE 2 : APPLY LEARNED BIAS
        // ----------------------------------------------------

        pred_temp_reg <= pred_temp_comb;
        pred_rain_reg <= pred_rain_comb;
        pred_wind_reg <= pred_wind_comb;


        // ----------------------------------------------------
        // STAGE 3 : REGISTERED OUTPUTS
        // ----------------------------------------------------

        pred_temp <= pred_temp_reg;
        pred_rain <= pred_rain_reg;
        pred_wind <= pred_wind_reg;


        // ----------------------------------------------------
        // ONLINE LEARNING UPDATE (WITH SATURATION)
        // learning rate = 1/8 using arithmetic shift
        // ----------------------------------------------------

        bias_temp <= bias_temp_sat;
        bias_rain <= bias_rain_sat;
        bias_wind <= bias_wind_sat;

    end

end

endmodule