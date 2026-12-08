import numpy as np

def get_fwhm(profile_1D,x_projdata=None):
    if x_projdata is None:
        x_projdata=np.arange(len(profile_1D))
    x0 = 0
    x1 = len(profile_1D)
    half_max = np.max(profile_1D)/2.
    max_projdata_i = np.where(profile_1D[x0:x1]==np.max(profile_1D[x0:x1]))[0][0]
    arr_lft = abs(profile_1D[x0:x1][:max_projdata_i]-half_max)
    res_lft_i = np.where(arr_lft==np.min(arr_lft))[0][0]
    dlft = abs(res_lft_i-max_projdata_i)
    arr_rgt = abs(profile_1D[x0:x1][max_projdata_i:]-half_max)
    res_rgt_i = np.where(arr_rgt==np.min(arr_rgt))[0][0]+max_projdata_i
    drght = res_rgt_i-max_projdata_i
    #sig_i = (dlft+drght)/2. # this is the sigma lenght in indeces
    fwhm_i = (dlft+drght) # this is the FWHM in indexes
    fwhm_pix = (x_projdata[x0:x1][int(fwhm_i)]-x_projdata[x0:x1][0])
    return fwhm_pix
    
    
def get_1D_projection(data,scale_to_max=False,n_degrees=360):
    cnt_data_x = int(len(data[1])/2.)
    cnt_data_y = int(len(data[0])/2.)
    projection_profile = np.zeros(len(data[1]))
    angles = np.linspace(0, 360, n_degrees, endpoint=False)
    for angle in angles:
        angle_rad = np.radians(angle)
        x_projection = cnt_data_x +np.cos(angle_rad) * np.arange(-cnt_data_x,+cnt_data_x+1)
        y_projection = cnt_data_y+ np.sin(angle_rad) * np.arange(-cnt_data_y,+cnt_data_y+1)
        x_projection_rnd = np.array([int(np.round(xi,0)) for xi in x_projection])
        y_projection_rnd = np.array([int(np.round(yi,0)) for yi in y_projection])
        prjprofrndi = [data[xi][yi] for xi,yi in zip(x_projection_rnd,y_projection_rnd)]
        projection_profile+=prjprofrndi
    proj_data =projection_profile/len(angles)
    if not scale_to_max:
        proj_data /=np.sum(proj_data) # normalised
    else:
        proj_data /=np.max(proj_data)
    return proj_data
