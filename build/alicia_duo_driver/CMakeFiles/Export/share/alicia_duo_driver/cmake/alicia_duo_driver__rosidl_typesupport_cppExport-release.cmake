#----------------------------------------------------------------
# Generated CMake target import file for configuration "Release".
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "alicia_duo_driver::alicia_duo_driver__rosidl_typesupport_cpp" for configuration "Release"
set_property(TARGET alicia_duo_driver::alicia_duo_driver__rosidl_typesupport_cpp APPEND PROPERTY IMPORTED_CONFIGURATIONS RELEASE)
set_target_properties(alicia_duo_driver::alicia_duo_driver__rosidl_typesupport_cpp PROPERTIES
  IMPORTED_LINK_DEPENDENT_LIBRARIES_RELEASE "rosidl_runtime_c::rosidl_runtime_c;rosidl_typesupport_cpp::rosidl_typesupport_cpp;rosidl_typesupport_c::rosidl_typesupport_c"
  IMPORTED_LOCATION_RELEASE "${_IMPORT_PREFIX}/lib/libalicia_duo_driver__rosidl_typesupport_cpp.so"
  IMPORTED_SONAME_RELEASE "libalicia_duo_driver__rosidl_typesupport_cpp.so"
  )

list(APPEND _IMPORT_CHECK_TARGETS alicia_duo_driver::alicia_duo_driver__rosidl_typesupport_cpp )
list(APPEND _IMPORT_CHECK_FILES_FOR_alicia_duo_driver::alicia_duo_driver__rosidl_typesupport_cpp "${_IMPORT_PREFIX}/lib/libalicia_duo_driver__rosidl_typesupport_cpp.so" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
