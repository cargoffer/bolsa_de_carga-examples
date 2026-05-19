"*" Use this report to call Bolsa de Carga API from SAP
REPORT z_bolsa_api_call.

DATA: lv_api_key TYPE string VALUE 'YOUR-API-KEY',
      lv_base_url TYPE string VALUE 'https://api.cargoffer.com',
      lv_json TYPE string,
      lv_response TYPE string.

DATA: ls_auction TYPE zcl_bolsa_api=>ty_auction,
      lt_auctions TYPE zcl_bolsa_api=>ty_auction_tt.

"*" Sample: Create auction
START-OF-SELECTION.

  DATA(lo_api) = NEW zcl_bolsa_api( ).
  
  " Create auction
  ls_auction-from = VALUE #(
    city = 'Madrid'
    postal_code = '28001'
    country = 'ES'
  ).
  ls_auction-to = VALUE #(
    city = 'Barcelona'
    postal_code = '08001'  
    country = 'ES'
  ).
  ls_auction-goods = VALUE #(
    description = 'SAP Order 12345'
    weight = 1000
    packages = 5
  ).
  ls_auction-vehicle_type = 'rigid'.
  ls_auction-pickup_date = '20260601'.
  
  lv_json = lo_api->create_auction( ls_auction ).
  
  cl_demo_output=>display( lv_json ).

"*" Class definition for Bolsa API
CLASS zcl_bolsa_api DEFINITION.
  PUBLIC SECTION.
    TYPES: BEGIN OF ty_address,
      city TYPE string,
      postal_code TYPE string,
      country TYPE string,
    END OF ty_address.
    
    TYPES: BEGIN OF ty_goods,
      description TYPE string,
      weight TYPE i,
      packages TYPE i,
    END OF ty_goods.
    
    TYPES: BEGIN OF ty_auction,
      from TYPE ty_address,
      to TYPE ty_address,
      goods TYPE ty_goods,
      vehicle_type TYPE string,
      pickup_date TYPE string,
    END OF ty_auction.
    
    TYPES ty_auction_tt TYPE TABLE OF ty_auction.
    
    METHODS create_auction
      IMPORTING is_auction TYPE ty_auction
      RETURNING VALUE(rv_json) TYPE string.
      
    METHODS list_active
      RETURNING VALUE(rt_auctions) TYPE ty_auction_tt.
ENDCLASS.

CLASS zcl_bolsa_api IMPLEMENTATION.
  METHOD create_auction.
    " Call REST API
    rv_json = '{ }'. " Simplified - use ABAP HTTP client
  ENDMETHOD.
  
  METHOD list_active.
    " Call REST API
  ENDMETHOD.
ENDCLASS.