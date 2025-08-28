# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_yahboomcar_kcftracker_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED yahboomcar_kcftracker_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(yahboomcar_kcftracker_FOUND FALSE)
  elseif(NOT yahboomcar_kcftracker_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(yahboomcar_kcftracker_FOUND FALSE)
  endif()
  return()
endif()
set(_yahboomcar_kcftracker_CONFIG_INCLUDED TRUE)

# output package information
if(NOT yahboomcar_kcftracker_FIND_QUIETLY)
  message(STATUS "Found yahboomcar_kcftracker: 0.0.0 (${yahboomcar_kcftracker_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'yahboomcar_kcftracker' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${yahboomcar_kcftracker_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(yahboomcar_kcftracker_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${yahboomcar_kcftracker_DIR}/${_extra}")
endforeach()
